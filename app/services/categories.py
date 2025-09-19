from bson import ObjectId
from bson.errors import InvalidId
from app.services import serializableDoc, serializableDocs
from app.schemas.categories import CategoriesCreate, CategoriesUpdate
from fastapi import HTTPException

class CategoryService:
    @staticmethod
    async def get_all_categories(db):
        category = await db["category"].find().to_list(None)
        return serializableDocs(category)
    
    @staticmethod
    async def create_category(categoryData: CategoriesCreate, db):
        category = await db["category"].insert_one(categoryData.model_dump())
        category = await db["category"].find_one({"_id": category.inserted_id})

        return serializableDoc(category)
    
    @staticmethod
    async def update_category(categoryId: str, categoryData: CategoriesUpdate, db):
        try:
            category = await db["category"].update_one({"_id": ObjectId(categoryId)}, {"$set": categoryData.model_dump(exclude_unset=True)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if category.matched_count == 0:
            raise HTTPException(detail="category Doesn't Exist", status_code=404)
        category = await db["category"].find_one({"_id": ObjectId(categoryId)})
        return serializableDoc(category)
    
    @staticmethod
    async def delete_category(categoryId: str, db):
        try:
            category = await db["category"].find_one({"_id": ObjectId(categoryId)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not category:
            raise HTTPException(detail="category Doesn't Exist", status_code=404)
        category = await db["category"].delete_one({"_id": ObjectId(categoryId)})

        