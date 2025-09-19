from pydantic import BaseModel
from typing import Optional

class ReviewCreate(BaseModel):
    content: str
    rating: int

class ReviewUpdate(BaseModel):
    book_id: Optional[str] = None
    content: Optional[str] = None
    rating: Optional[int] = None

class ReviewResponse(BaseModel):
    id: str
    book_id: str
    content: str
    rating: int