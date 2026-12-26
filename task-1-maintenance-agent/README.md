# Task 1: Intelligent Maintenance Agent
    cd task-1-maintenance-agent
    python main.py
    python main.py sample_inputs/complaints.txt   # writes sample_outputs/output.json

**Flow:** complaint -> LLM (or keyword rules) -> Pydantic validation -> safety guard -> SQLite -> JSON.

- `classifier.py`: classification, fallback and safety guard
- `models.py`: allowed categories and priorities
- `prompt.py`: LLM instructions
- `database.py`: table creation and parameterised insert

The `method` field shows whether the LLM or the rules produced each result.
**Limitation:** rules match keywords only and do not understand negation ("no smoke").
