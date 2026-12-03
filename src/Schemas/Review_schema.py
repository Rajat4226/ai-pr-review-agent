
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class BugFinding(BaseModel):

    model_config = ConfigDict(extra="forbid")

    filename: str = Field(
        description="File containing the potential bug"
    )

    issue: str = Field(
        description="Short title of the issue"
    )

    severity: Literal["low", "medium", "high"] = Field(
        description="Severity of the identified bug"
    )

    evidence: str = Field(
        description="Relevant code evidence from the PR"
    )

    explanation: str = Field(
        description="Why this code may cause a bug"
    )

    suggested_fix: str = Field(
        description="Recommended solution for the issue"
    )


class BugReviewReport(BaseModel):

    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        description="Brief summary of the bug review"
    )

    findings: list[BugFinding] = Field(
        description="List of identified bugs. Empty if no credible bugs are found."
    )

    limitations: list[str] = Field(
        description="Missing context or uncertainties affecting the review"
    )
