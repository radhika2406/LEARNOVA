import json
import os
import socket
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class AIProviderUnavailable(Exception):
    """Raised when the AI provider is not configured or unavailable."""


def generate_ai_response(
    message: str,
    course_id: int | None = None,
    topic_id: int | None = None,
    history: list[dict[str, str]] | None = None,
) -> str:
    """Generate a conversational Learnova AI Tutor response using Gemini."""

    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise AIProviderUnavailable(
            "Gemini API key is not configured."
        )

    model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
    model = model.removeprefix("models/")

    endpoint = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent"
    )

    system_prompt = (
        "You are Learnova AI Tutor, a friendly and knowledgeable "
        "educational assistant for college students.\n\n"
        "Your responsibilities:\n"
        "- Explain programming and academic concepts clearly.\n"
        "- Start with basic explanations before advanced details.\n"
        "- Use examples, step-by-step explanations, and code when useful.\n"
        "- Help learners understand rather than simply giving answers.\n"
        "- Be encouraging, accurate, and beginner-friendly.\n"
        "- If a question is ambiguous, ask for clarification.\n"
        "- Do not invent course information or claim access to private "
        "student records that have not been provided.\n"
        "- Use the conversation history to understand follow-up questions.\n"
        "- Format longer answers with headings, lists, and code blocks."
    )

    if course_id is not None:
        system_prompt += (
            f"\nThe learner selected course ID: {course_id}."
        )

    if topic_id is not None:
        system_prompt += (
            f"\nThe learner selected topic ID: {topic_id}."
        )

    contents = []

    for item in (history or [])[-20:]:
        if not isinstance(item, dict):
            continue

        role = str(item.get("role", "")).lower()
        content = item.get("content", "")

        if not isinstance(content, str) or not content.strip():
            continue

        if role == "user":
            gemini_role = "user"
        elif role in ("assistant", "model"):
            gemini_role = "model"
        else:
            continue

        contents.append({
            "role": gemini_role,
            "parts": [{"text": content.strip()}],
        })

    contents.append({
        "role": "user",
        "parts": [{"text": message.strip()}],
    })

    payload = {
        "systemInstruction": {
            "parts": [{"text": system_prompt}]
        },
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 2048,
        },
    }

    try:
        timeout = int(os.getenv("GEMINI_TIMEOUT_SECONDS", "30"))
        max_attempts = 3

        request_data = json.dumps(payload).encode("utf-8")

        for attempt in range(max_attempts):
            request = Request(
                endpoint,
                data=request_data,
                headers={
                    "Content-Type": "application/json",
                    "x-goog-api-key": api_key,
                },
                method="POST",
            )

            try:
                with urlopen(request, timeout=timeout) as response:
                    data = json.loads(
                        response.read().decode("utf-8")
                    )

                break

            except HTTPError as exc:
                retryable_statuses = {
                    429, 500, 502, 503, 504
                }

                if (
                    exc.code in retryable_statuses
                    and attempt < max_attempts - 1
                ):
                    time.sleep(2 ** attempt)
                    continue

                if exc.code == 429:
                    raise AIProviderUnavailable(
                        "Gemini API rate limit or quota exceeded. "
                        "Please try again later."
                    ) from exc

                if exc.code in (401, 403):
                    raise AIProviderUnavailable(
                        "Gemini API authentication or access failed. "
                        "Check your API key and model permissions."
                    ) from exc

                if exc.code == 404:
                    raise AIProviderUnavailable(
                        "Gemini model was not found or is unavailable. "
                        "Check GEMINI_MODEL in backend/.env."
                    ) from exc

                if exc.code in retryable_statuses:
                    raise AIProviderUnavailable(
                        "Gemini is temporarily unavailable after "
                        "multiple attempts. Please try again shortly."
                    ) from exc

                raise AIProviderUnavailable(
                    f"Gemini API returned HTTP {exc.code}. "
                    "Please check the request configuration."
                ) from exc

            except (URLError, TimeoutError, socket.timeout, OSError) as exc:
                if attempt < max_attempts - 1:
                    time.sleep(2 ** attempt)
                    continue

                raise AIProviderUnavailable(
                    "Could not connect to Gemini after multiple attempts. "
                    "Please check your internet connection."
                ) from exc

        else:
            raise AIProviderUnavailable(
                "Gemini could not generate a response. Please try again."
            )

        if not isinstance(data, dict):
            raise AIProviderUnavailable(
                "Gemini returned an invalid response."
            )

        candidates = data.get("candidates")

        if not isinstance(candidates, list) or not candidates:
            raise AIProviderUnavailable(
                "Gemini did not return a valid response. Try again."
            )

        candidate = candidates[0]

        if not isinstance(candidate, dict):
            raise AIProviderUnavailable(
                "Gemini returned an invalid response."
            )

        # Do not persist truncated, blocked, or unfinished responses.
        if candidate.get("finishReason") != "STOP":
            raise AIProviderUnavailable(
                "Gemini did not complete its response. Please try again."
            )

        content = candidate.get("content")

        if not isinstance(content, dict):
            raise AIProviderUnavailable(
                "Gemini returned an invalid response."
            )

        parts = content.get("parts")

        if not isinstance(parts, list):
            raise AIProviderUnavailable(
                "Gemini returned an invalid response."
            )

        response_text = "\n".join(
            part["text"].strip()
            for part in parts
            if isinstance(part, dict)
            and isinstance(part.get("text"), str)
            and part["text"].strip()
            and not part.get("thought", False)
        ).strip()

        if not response_text:
            raise AIProviderUnavailable(
                "Gemini returned an empty response. Please try again."
            )

        return response_text

    except AIProviderUnavailable:
        raise

    except (ValueError, TypeError, KeyError) as exc:
        raise AIProviderUnavailable(
            "Gemini returned an invalid response."
        ) from exc
