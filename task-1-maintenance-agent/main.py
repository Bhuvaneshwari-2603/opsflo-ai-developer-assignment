"""Usage: python main.py            (interactive)
       python main.py FILE       (one complaint per line)"""
import json
import sys
from pathlib import Path

from dotenv import load_dotenv
from pydantic import ValidationError

from classifier import classify
from database import save


def process(complaint: str) -> dict | None:
    try:
        result = classify(complaint)
    except ValidationError:
        print("Please enter a complaint of at least 3 characters.")
        return None
    record = {"id": save(result), **result.model_dump()}
    print(json.dumps(record, indent=2))
    return record


def main() -> None:
    load_dotenv()
    if len(sys.argv) > 1:
        lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
        records = [process(line) for line in lines if line.strip()]
        Path("sample_outputs/output.json").write_text(
            json.dumps([r for r in records if r], indent=2), encoding="utf-8")
        return
    while (text := input("Complaint (or 'exit'): ").strip()).lower() != "exit":
        process(text)


if __name__ == "__main__":
    main()
