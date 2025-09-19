from bson import ObjectId
from bson.errors import InvalidId
from fastapi import HTTPException
from app.schemas.authors import AuthorCreate, AuthorUpdate
from app.services import serializableDoc, serializableDocs
from pymongo import ReturnDocument

class AuthorService:
    @staticmethod
    async def get_all_authors(db):
        authors = await db["authors"].find().to_list(None)
        return serializableDocs(authors)

    @staticmethod
    async def get_author_by_id(authorId: str, db):
        try:
            author = await db["authors"].find_one({"_id": ObjectId(authorId)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not author:
            raise HTTPException(status_code=404, detail="Author not found.")
        
        return serializableDoc(author)
    
    @staticmethod
    async def create_author(AuthorData: AuthorCreate, db):
        author = await db["authors"].insert_one(AuthorData.model_dump())
        author = await db["authors"].find_one({"_id": author.inserted_id})

        return serializableDoc(author)
    
    @staticmethod
    async def update_author(authorId: str, AuthorData: AuthorUpdate, db):
        try:
            author = await db["authors"].update_one({"_id": ObjectId(authorId)}, {"$set": AuthorData.model_dump(exclude_unset=True)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if author.matched_count == 0:
            raise HTTPException(status_code=404, detail="Author not found.")
        author = await db["authors"].find_one({"_id": ObjectId(authorId)})
        return serializableDoc(author)
    
    @staticmethod
    async def delete_author(author_id: str, db):
        try:
            author = await db["authors"].find_one({"_id": ObjectId(author_id)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not author:
            raise HTTPException(status_code=404, detail="Author not found.")
        author = await db["authors"].delete_one({"_id": ObjectId(author_id)})
        
