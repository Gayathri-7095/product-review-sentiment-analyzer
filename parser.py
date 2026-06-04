from pydantic import BaseModel
from typing import List

class ReviewOutput(BaseModel):
    sentiment: str
    sentiment_score: float
    key_points: List[str]
    summary: str