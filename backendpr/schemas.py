from pydantic import BaseModel
from typing import Optional, List, Dict, Any


# =========================
# REQUEST SCHEMAS
# =========================

class CodeRequest(BaseModel):
    code: str
    language: Optional[str] = "auto"  # python / java / javascript
    user_id: str   # for per-device history


class DeleteHistoryRequest(BaseModel):
    ids: List[int]
    user_id: str


# =========================
# RESPONSE SCHEMAS
# =========================

class AnalysisResponse(BaseModel):
    status: str
    language: str
    output: str
    score: Optional[float] = None
    execution_time: Optional[str] = None


class DebugResponse(BaseModel):
    status: str
    language: str
    output: str
    execution_time: Optional[str] = None


class RegenerateResponse(BaseModel):
    status: str
    language: str
    output: str
    execution_time: Optional[str] = None


# =========================
# HISTORY SCHEMA (optional use internally)
# =========================

class HistoryResponse(BaseModel):
    id: int
    user_id: str
    language: str
    code: str
    analysis: Optional[str]
    debugging: Optional[str]
    regenerated_code: Optional[str]
    created_at: str