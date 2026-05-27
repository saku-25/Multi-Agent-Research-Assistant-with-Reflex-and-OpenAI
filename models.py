from pydantic import BaseModel, Field

# 1. The Quality Control Model
class Judgment(BaseModel):
    is_good_enough: bool = Field(description="True if score >= 0.85 and no major gaps.")
    score: float = Field(ge=0, le=1, description="Quality score from 0 to 1.")
    reason: str = Field(description="Short explanation of the decision.")
    missing_information: list[str] = Field(default_factory=list, description="Gaps to fix.")

# 2. The Final Report Model
class MarkdownResearchReport(BaseModel):
    markdown_report: str = Field(description="Complete Markdown report with headings, analysis, and citations.")
    
# 3. Our Custom Fact-Check Model
class FactCheckResult(BaseModel):
    claims_verified: int = Field(description="Number of claims verified.")
    flagged_claims: list[str] = Field(default_factory=list, description="Claims that couldn't be verified.")
    passed: bool = Field(description="True if all major claims are verified.")