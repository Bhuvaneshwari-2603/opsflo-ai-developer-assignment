"""Usage: python main.py            (interactive)
       python main.py FILE       (one request per line)"""
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

from llm_handler import create_client, run
from logger import log


def main() -> None:
    load_dotenv()
    try:
        client = create_client()
    except KeyError:
        sys.exit("LLM_API_KEY is missing. Copy .env.example to .env and add it.")

    def process(query: str) -> dict:
        try:
            output = run(query, client)
        except Exception as error:  # network or provider failure
            output = {"query": query, "error": type(error).__name__}
            log({"stage": "error", **output})
        print(json.dumps(output, indent=2))
        return output

    if len(sys.argv) > 1:
        lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
        outputs = [process(line) for line in lines if line.strip()]
        Path("sample_outputs/output.json").write_text(
            json.dumps(outputs, indent=2), encoding="utf-8")
        return
    while (text := input("Request (or 'exit'): ").strip()).lower() != "exit":
        if text:
            process(text)


if __name__ == "__main__":
    main()
