from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ExtractionMetadata(BaseModel):
    model_used: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    validation_score: Optional[float] = None
    pipeline_version: str = "1.0"

class CaseStructure(BaseModel):
    primary_issue: Optional[str] = None
    secondary_issues: List[str] = []
    petitioners_arguments: Optional[str] = None
    respondents_arguments: Optional[str] = None
    sections_of_law: List[dict] = []
    precedent_analysis: List[dict] = []
    courts_reasoning: Optional[str] = None
    final_judgment: Optional[str] = None
    headnotes: Optional[str] = None
    keywords: List[str] = []
    extraction_metadata: ExtractionMetadata = Field(default_factory=lambda: ExtractionMetadata(model_used="groq-llama-3.3-70b"))

class CaseDocument(BaseModel):
    case_id: str
    source_url: str
    metadata: dict = {}
    structured: CaseStructure = Field(default_factory=CaseStructure)
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
