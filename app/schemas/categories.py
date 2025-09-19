from pydantic import BaseModel

class CategoriesCreate(BaseModel):
    name: str

class CategoriesUpdate(BaseModel):
    name: str

class CategoriesResponse(BaseModel):
    id: str
    name: str