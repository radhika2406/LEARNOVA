import argparse
import csv
from pathlib import Path

from app.db.database import SessionLocal
from app.models.course import Course
from app.models.topic import Topic
from app.models.learning_material import LearningMaterial


# Project paths
BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent
MATERIAL_DIR = PROJECT_ROOT / "learning_material"
CSV_PATH = MATERIAL_DIR / "resource_index.csv"

COURSE_CODE = "python"


def prepare_materials(db):
    """Read the CSV and prepare three materials for every Python topic."""

    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    if len(rows) != 16:
        raise ValueError(
            f"Expected 16 topic rows, but found {len(rows)}."
        )

    course = db.query(Course).filter(
        Course.course_code == COURSE_CODE
    ).first()

    if not course:
        raise ValueError("Existing Python course was not found.")

    topics = db.query(Topic).filter(
        Topic.course_id == course.id
    ).all()

    topics_by_source_id = {}

    for topic in topics:
        if topic.source_topic_id:
            if topic.source_topic_id in topics_by_source_id:
                raise ValueError(
                    f"Duplicate topic source ID: {topic.source_topic_id}"
                )

            topics_by_source_id[topic.source_topic_id] = topic

    prepared = []
    seen_topic_ids = set()

    for row in rows:
        source_id = row["Topic_id"].strip()

        topic = topics_by_source_id.get(source_id)

        if not topic:
            raise ValueError(
                f"Topic not found in database: {source_id}"
            )

        if topic.id in seen_topic_ids:
            raise ValueError(
                f"Duplicate CSV entry for topic: {source_id}"
            )

        seen_topic_ids.add(topic.id)

        lesson_path = MATERIAL_DIR / "programming" / "python" / row["Lesson_File"]

        if not lesson_path.is_file():
            raise FileNotFoundError(
                f"Lesson file not found: {lesson_path}"
            )

        lesson_content = lesson_path.read_text(encoding="utf-8")

        content_status = row["Content_Status"].strip()
        verification_status = (
            row["Resource_Verification_Status"].strip()
        )

        common = {
            "topic_id": topic.id,
            "description": f"Learning resource for {topic.title}",
            "content_status": content_status,
            "resource_verification_status": verification_status,
        }

        prepared.extend([
            {
                **common,
                "title": f"{topic.title} - Lesson",
                "material_type": "lesson",
                "content_text": lesson_content,
                "content_url": None,
            },
            {
                **common,
                "title": f"{topic.title} - PDF",
                "material_type": "pdf",
                "content_text": None,
                "content_url": row["PDF_File_Link"].strip(),
            },
            {
                **common,
                "title": f"{topic.title} - Video",
                "material_type": "video",
                "content_text": None,
                "content_url": row["YouTube_Video_Link"].strip(),
            },
        ])

    if len(prepared) != 48:
        raise ValueError(
            f"Expected 48 materials, prepared {len(prepared)}."
        )

    return prepared


def import_materials(db, prepared, commit=False, update_existing=False):
    """Insert new materials or optionally update existing ones."""

    inserted = 0
    updated = 0
    skipped = 0

    for data in prepared:
        existing = db.query(LearningMaterial).filter(
            LearningMaterial.topic_id == data["topic_id"],
            LearningMaterial.material_type == data["material_type"],
            LearningMaterial.title == data["title"],
        ).first()

        if existing:
            if update_existing:
                updated += 1

                if commit:
                    for key, value in data.items():
                        setattr(existing, key, value)
            else:
                skipped += 1

            continue

        inserted += 1

        if commit:
            db.add(LearningMaterial(**data))

    print("\nImport report")
    print("----------------------------")
    print(f"Prepared materials: {len(prepared)}")
    print(f"New materials:      {inserted}")
    print(f"Existing skipped:   {skipped}")
    print(f"Existing updated:   {updated}")

    if commit:
        db.commit()
        print("\nDatabase changes committed successfully.")
    else:
        db.rollback()
        print("\nDRY RUN: No database changes were made.")


def main():
    parser = argparse.ArgumentParser(
        description="Import Python learning materials into Learnova."
    )

    parser.add_argument(
        "--commit",
        action="store_true",
        help="Save changes to the database."
    )

    parser.add_argument(
        "--update-existing",
        action="store_true",
        help="Update existing matching materials instead of skipping."
    )

    args = parser.parse_args()

    db = SessionLocal()

    try:
        prepared = prepare_materials(db)

        import_materials(
            db,
            prepared,
            commit=args.commit,
            update_existing=args.update_existing,
        )

    except Exception as error:
        db.rollback()
        print(f"\nImport failed: {error}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
