from fastapi import APIRouter, Depends, HTTPException
from app.schemas.users import UserResponse
from typing import List
from app.services.reviews import ReviewService
from app.database import get_database
from app.schemas.reviews import ReviewCreate, ReviewUpdate, ReviewResponse

router = APIRouter(prefix="/books")

@router.get("/{bookId}/reviews", response_model=List[ReviewResponse], status_code=200)
async def get_all_review_by_book(bookId: str, db = Depends(get_database)):
    try:
        review = await ReviewService.get_review_by_book_id(bookId, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.post("/{bookId}/reviews", response_model=ReviewResponse, status_code=201)
async def create_review(bookId: str, reviewData: ReviewCreate, db = Depends(get_database)):
    try:
        review = await ReviewService.create_review(bookId, reviewData, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.put("/{bookId}/reviews/{reviewId}", response_model=ReviewResponse, status_code=200)
async def update_review(bookId: str, reviewId: str, reviewData: ReviewUpdate, db = Depends(get_database)):
    try:
        review = await ReviewService.update_review(bookId, reviewId, reviewData, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.delete("/{bookId}/reviews/{reviewId}", status_code=204)
async def delete_review(bookId: str, reviewId: str, db = Depends(get_database)):
    try:
        review = await ReviewService.delete_review(bookId, reviewId, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")