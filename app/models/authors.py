from pydantic import BaseModel

from typing import List
class Author(BaseModel):
    name: str
    age: int
    gender: str
    total_published: int
    average_rating: int
    awards: List[str]