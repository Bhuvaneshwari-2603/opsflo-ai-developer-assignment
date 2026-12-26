"""LLM classification with a rule-based fallback."""
import json
import os
import re

from models import Classification, ComplaintResult
from prompt import SYSTEM_PROMPT

# Checked in this order: a "temperature sensor" fault is Sensor, not Electrical.
CATEGORY_KEYWORDS = {
    "Sensor": r"sensor|readings?|calibrat\w*|detector|gauge",
    "Electrical": r"wir(e|es|ing)|motor|voltage|fuse|circuit|spark\w*|power|electric\w*|cable",
    "Mechanical": r"belt|bearing|gear\w*|roller|shaft|vibrat\w*|leak\w*|noises?|pump|jam\w*",
}
HIGH = r"stopped|smoke|burn\w*|fire|spark\w*|shock|overheat\w*|damaged|exposed"
LOW = r"minor|slight\w*|routine|cosmetic|paint|loose cover"


def _found(pattern: str, text: str) -> bool:
    return re.search(rf"\b({pattern})\b", text.lower()) is not None


def classify_by_rules(complaint: str) -> Classification:
    category = next((name for name, pattern in CATEGORY_KEYWORDS.items()
                     if _found(pattern, complaint)), "Unknown")
    if _found(HIGH, complaint):
        priority = "High"
    elif _found(LOW, complaint):
        priority = "Low"
    else:
        priority = "Medium"
    return Classification(category=category, priority=priority)


def classify_by_llm(complaint: str) -> Classification:
    from openai import OpenAI

    client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                    base_url=os.getenv("LLM_BASE_URL"), timeout=30)
    response = client.chat.completions.create(
        model=os.environ["LLM_MODEL"],
        temperature=0,
        response_format={"type": "json_object"},
        messages=[{"role": "system", "content": SYSTEM_PROMPT},
                  {"role": "user", "content": complaint}],
    )
    return Classification(**json.loads(response.choices[0].message.content))


def classify(complaint: str) -> ComplaintResult:
    complaint = complaint.strip()
    rules = classify_by_rules(complaint)
    result, method = rules, "rules"
    if os.getenv("LLM_API_KEY"):
        try:
            result, method = classify_by_llm(complaint), "llm"
        except Exception as error:  # network, quota or invalid model output
            print(f"LLM unavailable ({type(error).__name__}); using rules.")
    # Safety guard: the LLM may not downgrade an obvious hazard.
    priority = "High" if rules.priority == "High" else result.priority
    return ComplaintResult(complaint=complaint, category=result.category,
                           priority=priority, method=method)
