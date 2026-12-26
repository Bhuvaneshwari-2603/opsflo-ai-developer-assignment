# Task 5: Structured Tool Calling
Needs an API key in `.env`.

    cd task-5-tool-calling
    python -m unittest -v                        # offline tests
    python main.py
    python main.py sample_inputs/requests.txt    # writes sample_outputs/output.json

**Flow:** request -> LLM picks a tool -> strict validation -> Python runs it -> LLM writes the reply.

- `functions.py`: the three tools (summary is extractive)
- `schemas.py`: argument rules
- `executor.py`: allow-list, validation, execution
- `llm_handler.py`: tool-calling cycle
- `logger.py`: decision, arguments and final response in `logs/execution_logs.jsonl`
