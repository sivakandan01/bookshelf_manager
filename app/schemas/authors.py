from pydantic import BaseModel
from typing import List, Optional
class AuthorCreate(BaseModel):
    name: str
    age: int
    gender: str
    total_published: int
    average_rating: int
    awards: Optional[List[str]] = []

class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = 0
    gender: Optional[str] = None
    total_published: Optional[int] = 0
    average_rating: Optional[int] = 0
    awards: Optional[List[str]] = []

class AuthorResponse(BaseModel):
    id: str
    name: str
    age: int
    gender: str
    total_published: int
    average_rating: int
    awards: Optional[List[str]] = []