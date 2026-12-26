"""The three tools."""
import re


def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    return {"total_cost": round(hours * cost_per_hour, 2)}


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    return {"total_cost": round(parts_cost + labor_cost, 2)}


def generate_summary(report_text: str) -> dict:
    """Extractive summary: the first sentence plus up to two key sentences."""
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", report_text.strip()) if s]
    key = r"fail|fault|replace|repair|stop|leak|overheat|recommend|damage"
    important = [s for s in sentences[1:] if re.search(key, s, re.I)]
    return {"summary": " ".join(sentences[:1] + important[:2])}
