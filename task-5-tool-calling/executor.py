"""Validate arguments, then run a tool from a fixed allow-list (never eval)."""
import json

from pydantic import ValidationError

import functions
from schemas import DowntimeInput, RepairInput, SummaryInput

TOOLS = {
    "calculate_downtime": (functions.calculate_downtime, DowntimeInput,
                           "Calculate the total equipment downtime cost."),
    "estimate_repair_cost": (functions.estimate_repair_cost, RepairInput,
                             "Calculate total repair cost from parts and labour."),
    "generate_summary": (functions.generate_summary, SummaryInput,
                         "Summarize a maintenance report."),
}


def tool_definitions() -> list[dict]:
    return [{"type": "function", "function": {
        "name": name, "description": description,
        "parameters": schema.model_json_schema()}}
        for name, (_, schema, description) in TOOLS.items()]


def execute(name: str, raw_arguments: str) -> dict:
    output = {"tool_name": name, "status": "error"}
    if name not in TOOLS:
        return {**output, "error": "Unknown tool"}
    function, schema, _ = TOOLS[name]
    try:
        args = schema.model_validate(json.loads(raw_arguments))
    except json.JSONDecodeError:
        return {**output, "error": "Arguments are not valid JSON"}
    except ValidationError as error:
        details = [f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in error.errors()]
        return {**output, "error": details}
    return {**output, "status": "success", "result": function(**args.model_dump())}
