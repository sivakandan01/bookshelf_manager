from bson import ObjectId
from bson.errors import InvalidId
from app.services import serializableDoc, serializableDocs
from app.schemas.reviews import ReviewCreate, ReviewUpdate
from fastapi import HTTPException

class ReviewService:
    @staticmethod
    async def get_review_by_book_id(bookId: str, db):
        try:
            review = await db["review"].find({"book_id": bookId}).to_list(None)
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        return serializableDocs(review)
    
    @staticmethod
    async def create_review(bookId: str, reviewData: ReviewCreate, db):
        data = {
            "book_id": bookId,
            "content": reviewData.content,
            "rating": reviewData.rating
        }
        review = await db["review"].insert_one(data)
        review = await db["review"].find_one({"_id": review.inserted_id})

        return serializableDoc(review)
    
    @staticmethod
    async def update_review(bookId: str, reviewId: str, reviewData: ReviewUpdate, db):
        try:
            review = await db["review"].update_one({"_id": ObjectId(reviewId), "book_id": bookId}, {"$set": reviewData.model_dump(exclude_unset=True)})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if review.matched_count == 0:
            raise HTTPException(detail="Review Doesn't Exist", status_code=404)
        review = await db["review"].find_one({"_id": ObjectId(reviewId), "book_id": bookId})
        return serializableDoc(review)
    
    @staticmethod
    async def delete_review(bookId: str, reviewId: str, db):
        try:
            review = await db["review"].find_one({"_id": ObjectId(reviewId), "book_id": bookId})
        except InvalidId:
            raise HTTPException(status_code=404, detail="Invalid Object Id.")
        if not review:
            raise HTTPException(detail="Review Doesn't Exist", status_code=404)
        review = await db["review"].delete_one({"_id": ObjectId(reviewId), "book_id": bookId})

        