"""Append one JSON object per line."""
import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path("logs/execution_logs.jsonl")


def log(entry: dict) -> None:
    LOG_FILE.parent.mkdir(exist_ok=True)
    entry = {"timestamp": datetime.now(timezone.utc).isoformat(), **entry}
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(entry) + "\n")
