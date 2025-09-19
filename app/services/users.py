from bson import ObjectId
from bson.errors import InvalidId
from fastapi import HTTPException
from app.schemas.users import UserCreate, UserUpdate
from app.services import serializableDoc, serializableDocs

class UserService:
    @staticmethod
    async def get_all_users(db):
        user = await db["users"].find().to_list(None)
        return serializableDocs(user)

    @staticmethod
    async def get_user_by_id(userId: str, db):
        try:
            user = await db["users"].find_one({"_id": ObjectId(userId)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
        return serializableDoc(user)
    
    @staticmethod
    async def create_user(userData: UserCreate, db):
        existing = await db["users"].find_one({"email": userData.email})

        if existing:
            return HTTPException(detail="User Already Exist", status_code=404)

        user = await db["users"].insert_one(userData.model_dump())
        user = await db["users"].find_one({"_id": user.inserted_id})

        return serializableDoc(user)
    
    @staticmethod
    async def update_user(userId: str, userData: UserUpdate, db):
        try:
            user = await db["users"].update_one({"_id": ObjectId(userId)}, {"$set": userData.model_dump(exclude_unset=True)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if user.matched_count == 0:
            raise HTTPException(status_code=404, detail="User not found.")
        user = await db["users"].find_one({"_id": ObjectId(userId)})
        return serializableDoc(user)
    
    @staticmethod
    async def delete_user(userId: str, db):
        try:
            user = await db["users"].find_one({"_id": ObjectId(userId)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
        user = await db["users"].delete_one({"_id": ObjectId(userId)})
        
