from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.services.categories import CategoryService
from app.database import get_database
from app.schemas.categories import CategoriesCreate, CategoriesUpdate, CategoriesResponse

router = APIRouter(prefix="/categories")

@router.get("/", response_model=List[CategoriesResponse], status_code=200)
async def get_all_categories(db = Depends(get_database)):
    try:
        review = await CategoryService.get_all_categories(db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.post("/", response_model=CategoriesResponse, status_code=201)
async def create_category(categoryData: CategoriesCreate, db = Depends(get_database)):
    try:
        review = await CategoryService.create_category(categoryData, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.put("/{categoryId}", response_model=CategoriesResponse, status_code=200)
async def update_category(categoryId: str, categoryData: CategoriesUpdate, db = Depends(get_database)):
    try:
        review = await CategoryService.update_category(categoryId, categoryData, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.delete("/{categoryId}", status_code=204)
async def delete_category(categoryId: str, db = Depends(get_database)):
    try:
        review = await CategoryService.delete_category(categoryId, db)
        return review
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")