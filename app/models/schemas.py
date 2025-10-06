from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TranscriptionResult(BaseModel):
    id: int | None = None
    filename: str
    transcript: str
    language: Optional[str] = None
    sentiment_label: Optional[str] = None
    sentiment_score: Optional[float] = None
    keywords: List[str] = []
    escalate: bool = False
    created_at: datetime | None = None
