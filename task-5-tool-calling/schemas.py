"""Strict argument schemas: no type coercion, no extra fields, no negatives."""
from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)


class DowntimeInput(Strict):
    hours: float = Field(ge=0)
    cost_per_hour: float = Field(ge=0)


class RepairInput(Strict):
    parts_cost: float = Field(ge=0)
    labor_cost: float = Field(ge=0)


class SummaryInput(Strict):
    report_text: str = Field(min_length=20)
