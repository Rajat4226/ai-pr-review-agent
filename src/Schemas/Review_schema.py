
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



class SecurityFinding(BaseModel):

    model_config = ConfigDict(extra="forbid")

    filename: str = Field(
        description="File containing the security vulnerability"
    )

    issue: str = Field(
        description="Short title of the security issue"
    )

    vulnerability_type: str = Field(
        description="Type of vulnerability, such as broken access control"
    )

    severity: Literal["low", "medium", "high"] = Field(
        description="Severity based on security impact and exploitability"
    )

    evidence: str = Field(
        description="Relevant code evidence without exposing secret values"
    )

    explanation: str = Field(
        description="Why this code introduces a security risk"
    )

    suggested_fix: str = Field(
        description="Recommended security remediation"
    )


class SecurityReviewReport(BaseModel):

    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        description="Brief summary of the security review"
    )

    findings: list[SecurityFinding] = Field(
        description="Security findings. Empty if no credible issues are found."
    )

    limitations: list[str] = Field(
        description="Missing information and review uncertainties"
    )


class TestingFinding(BaseModel):

    model_config = ConfigDict(extra="forbid")

    filename: str = Field(
        description="File associated with the testing gap"
    )

    issue: str = Field(
        description="Short title of the testing issue"
    )

    severity: Literal["low", "medium", "high"] = Field(
        description="Risk associated with the missing test"
    )

    evidence: str = Field(
        description="Code evidence supporting the testing gap"
    )

    explanation: str = Field(
        description="Why the missing test is important"
    )

    test_scenario: str = Field(
        description="Specific scenario that should be tested"
    )

    suggested_fix: str = Field(
        description="Recommended test case or testing improvement"
    )


class TestingReviewReport(BaseModel):

    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        description="Summary of the testing review"
    )

    findings: list[TestingFinding] = Field(
        description="Identified testing gaps"
    )

    limitations: list[str] = Field(
        description="Missing test context and review uncertainties"
    )
