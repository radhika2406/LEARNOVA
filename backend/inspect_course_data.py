import json
import csv
from pathlib import Path

ROOT = Path("..") / "courses"

samples = [
    ROOT / "programming" / "java",
    ROOT / "computer_science" / "oop",
]

for folder in samples:
    print("\n" + "=" * 60)
    print("COURSE:", folder.name)
    print("=" * 60)

    syllabus = json.loads(
        (folder / "syllabus.json").read_text(encoding="utf-8")
    )

    topics = json.loads(
        (folder / "topics.json").read_text(encoding="utf-8")
    )

    with open(
        folder / "questions.csv",
        encoding="utf-8-sig",
        newline=""
    ) as f:
        reader = csv.DictReader(f)
        first_question = next(reader, None)
        headers = reader.fieldnames

    print("\nSYLLABUS KEYS:")
    print(list(syllabus.keys()))

    print("\nSYLLABUS CONTENT:")
    print(json.dumps(syllabus, indent=2, ensure_ascii=False)[:2500])

    print("\nFIRST TOPIC:")
    print(json.dumps(topics[0], indent=2, ensure_ascii=False))

    print("\nCSV HEADERS:")
    print(headers)

    print("\nFIRST QUESTION:")
    print(json.dumps(first_question, indent=2, ensure_ascii=False))

print("\nINSPECTION COMPLETE")