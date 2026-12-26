# OpsFlo AI Developer Intern Assignment
- **Task 1:** Intelligent Maintenance Agent (LLM + rules, Pydantic, SQLite)
- **Task 5:** Structured Tool Calling (LLM tool calling, strict schemas, logging)

## Setup (Python 3.10+, run from the repository root)
```
python -m venv venv
venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         (Mac/Linux: cp .env.example .env)
```
Add a Groq API key (console.groq.com) to `.env`. Task 1 also runs without a key using rules.

## Run
See the README in each task folder. Design notes are in `documentation/`.
