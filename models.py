from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class DisruptionEvent(BaseModel):
    type: Literal[
        "strike",
        "port_closure",
        "natural_disaster",
        "factory_incident",
        "transport_disruption",
        "other",
    ]
    company: str | None = None
    location: str | None = None
    commodity: str | None = None
    severity: int = Field(ge=1, le=5)
    event_date: date | None = None
    evidence_quote: str = Field(min_length=1)


class Article(BaseModel):
    title: str
    url: str
    source: str
    text: str
    published: datetime


if __name__ == "__main__":
    # 1. Valid event (optional fields left out default to None)
    valid_event = DisruptionEvent(
        type="port_closure",
        location="Rotterdam",
        severity=4,
        evidence_quote="Operations at the port of Rotterdam were halted overnight.",
    )
    print("Valid event:")
    print(valid_event)

    # 2. Invalid event (severity=7 fails ge=1, le=5)
    print("\nTesting severity=7:")
    try:
        DisruptionEvent(
            type="port_closure",
            location="Rotterdam",
            severity=7,
            evidence_quote="Operations at the port of Rotterdam were halted overnight.",
        )
    except ValidationError as e:
        print("Validation failed as expected:")
        print(e)
