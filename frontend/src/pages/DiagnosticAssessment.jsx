import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import DashboardLayout from "../components/DashboardLayout";
import "./DiagnosticAssessment.css";

const OPTION_KEYS = ["a", "b", "c", "d"];

function getCourseId(course) {
  return course.id ?? course.course_id;
}

function getCourseName(course) {
  return (
    course.course_name ||
    course.course_title ||
    course.title ||
    course.name ||
    course.course_code ||
    "Untitled Course"
  );
}

function DiagnosticAssessment() {
  const navigate = useNavigate();

  const [courses, setCourses] = useState([]);
  const [selectedCourse, setSelectedCourse] = useState("");
  const [assessment, setAssessment] = useState(null);
  const [answers, setAnswers] = useState({});
  const [currentIndex, setCurrentIndex] = useState(0);
  const [result, setResult] = useState(null);

  const [loadingCourses, setLoadingCourses] = useState(true);
  const [starting, setStarting] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    const loadCourses = async () => {
      try {
        const response = await api.get("/courses/");
        if (!active) return;

        const data = Array.isArray(response.data)
          ? response.data
          : response.data?.courses || [];

        setCourses(data);

        if (data.length > 0) {
          setSelectedCourse(String(getCourseId(data[0])));
        }
      } catch (err) {
        if (active) {
          setError(
            err.response?.data?.detail || "Unable to load courses."
          );
        }
      } finally {
        if (active) setLoadingCourses(false);
      }
    };

    loadCourses();

    return () => {
      active = false;
    };
  }, []);

  const questions = assessment?.questions || [];
  const currentQuestion = questions[currentIndex];

  const answeredCount = useMemo(
    () => Object.keys(answers).length,
    [answers]
  );

  const progress = questions.length
    ? ((currentIndex + 1) / questions.length) * 100
    : 0;

  const startAssessment = async () => {
    if (!selectedCourse) {
      setError("Please select a course first.");
      return;
    }

    setStarting(true);
    setError("");

    try {
      const response = await api.post(
        `/diagnostic-assessment/course/${selectedCourse}/start`
      );

      setAssessment(response.data);
      setAnswers({});
      setCurrentIndex(0);
      setResult(null);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to start the diagnostic assessment."
      );
    } finally {
      setStarting(false);
    }
  };

  const selectAnswer = (questionId, option) => {
    setAnswers((previous) => ({
      ...previous,
      [questionId]: option,
    }));
  };

  const submitAssessment = async () => {
    if (!assessment) return;

    const unanswered = questions.length - answeredCount;

    const confirmed = window.confirm(
      unanswered > 0
        ? `You have ${unanswered} unanswered question(s). They will count as incorrect. Submit anyway?`
        : "Are you sure you want to submit your assessment?"
    );

    if (!confirmed) return;

    setSubmitting(true);
    setError("");

    try {
      const response = await api.post(
        `/diagnostic-assessment/${assessment.assessment_id}/submit`,
        { answers }
      );

      setResult(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to submit the diagnostic assessment."
      );
    } finally {
      setSubmitting(false);
    }
  };

  const restartScreen = () => {
    setAssessment(null);
    setAnswers({});
    setCurrentIndex(0);
    setResult(null);
    setError("");
  };

  if (loadingCourses) {
    return (
      <DashboardLayout
        title="Diagnostic Assessment"
        subtitle="Preparing your course list..."
      >
        <div className="diagnostic-loading">Loading courses...</div>
      </DashboardLayout>
    );
  }

  if (result) {
    const topicResults = Object.values(result.topic_results || {});

    return (
      <DashboardLayout
        title="Diagnostic Results"
        subtitle="Your initial learning assessment is complete."
      >
        <section className="diagnostic-result-card">
          <div className="diagnostic-result-label">
            INITIAL ASSESSMENT RESULT
          </div>

          <div className="diagnostic-score">
            {result.overall_score_pct}%
          </div>

          <h2>
            {String(result.initial_level || "Not classified").toUpperCase()}
          </h2>

          <p>
            You answered {result.correct_count} correctly out of{" "}
            {result.total_questions} questions.
          </p>

          <div className="diagnostic-result-progress">
            <div
              style={{
                width: `${result.overall_score_pct}%`,
              }}
            />
          </div>

          <div className="diagnostic-result-stats">
            <div>
              <strong>{result.correct_count}</strong>
              <span>Correct</span>
            </div>
            <div>
              <strong>
                {result.total_questions - result.correct_count}
              </strong>
              <span>Incorrect / Skipped</span>
            </div>
            <div>
              <strong>{topicResults.length}</strong>
              <span>Topics Assessed</span>
            </div>
          </div>
        </section>

        <section className="diagnostic-topic-section">
          <div className="diagnostic-section-heading">
            <h2>Topic-wise Performance</h2>
            <p>
              Your initial mastery level for each assessed topic.
            </p>
          </div>

          <div className="diagnostic-topic-grid">
            {topicResults.map((topic) => (
              <article
                className="diagnostic-topic-card"
                key={topic.topic_id}
              >
                <div className="diagnostic-topic-top">
                  <h3>{topic.topic_name || topic.topic_id}</h3>
                  <span className={`mastery-${String(
                    topic.mastery_level || "unknown"
                  ).toLowerCase()}`}>
                    {topic.mastery_level || "Unknown"}
                  </span>
                </div>

                <div className="diagnostic-topic-progress">
                  <div
                    style={{
                      width: `${topic.score_pct || 0}%`,
                    }}
                  />
                </div>

                <p>
                  {topic.correct_count}/{topic.total_questions} correct
                  <strong>{topic.score_pct}%</strong>
                </p>
              </article>
            ))}
          </div>
        </section>

        <div className="diagnostic-result-actions">
          <button
            type="button"
            onClick={() =>
                    navigate(`/learner-analytics?courseId=${selectedCourse}`)
            }
          >
            View Learning Analytics
          </button>

          <button
            type="button"
            className="diagnostic-secondary-button"
            onClick={() => navigate("/recommendations")}
          >
            View Recommendations
          </button>
        </div>
      </DashboardLayout>
    );
  }

  if (!assessment) {
    return (
      <DashboardLayout
        title="Diagnostic Assessment"
        subtitle="Discover your current knowledge and identify learning gaps."
      >
        <section className="diagnostic-start-card">
          <div className="diagnostic-start-icon">✦</div>

          <h2>Find Your Starting Point</h2>

          <p>
            Take a 24-question assessment to evaluate your current
            understanding across the selected course.
          </p>

          <div className="diagnostic-info-grid">
            <div>
              <strong>24</strong>
              <span>Total Questions</span>
            </div>
            <div>
              <strong>16</strong>
              <span>Topics Covered</span>
            </div>
            <div>
              <strong>3</strong>
              <span>Difficulty Levels</span>
            </div>
          </div>

          <div className="diagnostic-difficulty">
            <span>8 Easy</span>
            <span>8 Medium</span>
            <span>8 Hard</span>
          </div>

          <label htmlFor="diagnostic-course">
            Select Course
          </label>

          <select
            id="diagnostic-course"
            value={selectedCourse}
            onChange={(event) => setSelectedCourse(event.target.value)}
          >
            {courses.map((course) => (
              <option
                key={getCourseId(course)}
                value={String(getCourseId(course))}
              >
                {getCourseName(course)}
              </option>
            ))}
          </select>

          {error && (
            <div className="diagnostic-error">{error}</div>
          )}

          <button
            type="button"
            className="diagnostic-primary-button"
            disabled={starting || !selectedCourse}
            onClick={startAssessment}
          >
            {starting ? "Preparing Assessment..." : "Start Assessment"}
          </button>

          <p className="diagnostic-note">
            Your answers will be evaluated after submission.
            Unanswered questions count as incorrect.
          </p>
        </section>
      </DashboardLayout>
    );
  }

  if (!currentQuestion) {
    return (
      <DashboardLayout title="Diagnostic Assessment">
        <div className="diagnostic-error">
          No questions were returned by the assessment service.
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout
      title="Diagnostic Assessment"
      subtitle={`Assessing ${assessment.course_name}`}
    >
      <section className="diagnostic-attempt-card">
        <div className="diagnostic-attempt-header">
          <span>
            Question {currentIndex + 1} of {questions.length}
          </span>
          <span>
            {answeredCount} / {questions.length} Answered
          </span>
        </div>

        <div className="diagnostic-progress-track">
          <div style={{ width: `${progress}%` }} />
        </div>

        <div className="diagnostic-question-meta">
          <span>
            {currentQuestion.difficulty || "Question"}
          </span>
          <span>
            {currentQuestion.topic || currentQuestion.topic_id}
          </span>
        </div>

        <h2>{currentQuestion.question}</h2>

        <div className="diagnostic-options">
          {OPTION_KEYS.map((option) => {
            const questionId = currentQuestion.question_id;
            const isSelected = answers[questionId] === option;

            return (
              <button
                type="button"
                key={option}
                className={`diagnostic-option ${
                  isSelected ? "selected" : ""
                }`}
                onClick={() => selectAnswer(questionId, option)}
              >
                <span className="diagnostic-option-letter">
                  {option.toUpperCase()}
                </span>
                <span>
                  {currentQuestion[`option_${option}`]}
                </span>
              </button>
            );
          })}
        </div>

        {error && (
          <div className="diagnostic-error">{error}</div>
        )}

        <div className="diagnostic-navigation">
          <button
            type="button"
            className="diagnostic-secondary-button"
            disabled={currentIndex === 0}
            onClick={() => setCurrentIndex((index) => index - 1)}
          >
            Previous
          </button>

          {currentIndex < questions.length - 1 ? (
            <button
              type="button"
              className="diagnostic-primary-button"
              onClick={() => setCurrentIndex((index) => index + 1)}
            >
              Next Question
            </button>
          ) : (
            <button
              type="button"
              className="diagnostic-primary-button"
              disabled={submitting}
              onClick={submitAssessment}
            >
              {submitting ? "Submitting..." : "Submit Assessment"}
            </button>
          )}
        </div>

        <div className="diagnostic-question-numbers">
          {questions.map((question, index) => (
            <button
              type="button"
              key={question.question_id}
              className={[
                index === currentIndex ? "active" : "",
                answers[question.question_id] ? "answered" : "",
              ].join(" ")}
              onClick={() => setCurrentIndex(index)}
              aria-label={`Go to question ${index + 1}`}
            >
              {index + 1}
            </button>
          ))}
        </div>
      </section>
    </DashboardLayout>
  );
}

export default DiagnosticAssessment;
