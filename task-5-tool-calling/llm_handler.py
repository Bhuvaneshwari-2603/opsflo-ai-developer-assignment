"""Tool-calling cycle: model decides, we validate and execute, model replies."""
import json
import os

from executor import execute, tool_definitions
from logger import log

SYSTEM_PROMPT = (
    "You are a maintenance assistant. Call a tool only when the request needs it. "
    "Never invent missing values; ask the user for them. "
    "For unrelated questions, say you handle maintenance costs and reports only.")


def create_client():
    from openai import OpenAI

    return OpenAI(api_key=os.environ["LLM_API_KEY"],
                  base_url=os.getenv("LLM_BASE_URL"), timeout=30)


def run(query: str, client) -> dict:
    model = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": query}]
    reply = client.chat.completions.create(
        model=model, messages=messages, temperature=0,
        tools=tool_definitions(), tool_choice="auto").choices[0].message
    calls = reply.tool_calls or []
    decision = [c.function.name for c in calls] or "no_tool"
    arguments = [c.function.arguments for c in calls]
    log({"stage": "decision", "query": query, "decision": decision,
         "arguments": arguments})

    results = []
    if calls:
        messages.append({"role": "assistant", "content": reply.content or "",
                         "tool_calls": [c.model_dump() for c in calls]})
        for call in calls:
            result = execute(call.function.name, call.function.arguments)
            results.append(result)
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result)})
        answer = client.chat.completions.create(
            model=model, messages=messages, temperature=0,
            tools=tool_definitions(), tool_choice="none",
        ).choices[0].message.content
    else:
        answer = reply.content

    output = {"query": query, "decision": decision, "tool_results": results,
              "response": answer}
    log({"stage": "final", **output})
    return output
