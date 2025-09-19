from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.services.authors import AuthorService
from app.database import get_database
from app.schemas.authors import AuthorCreate, AuthorUpdate, AuthorResponse

router = APIRouter(prefix="/authors")

@router.get("/", response_model=List[AuthorResponse], status_code=200)
async def get_users(db = Depends(get_database)):
    try:
        authors = await AuthorService.get_all_authors(db)
        return authors
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.get("/{authorId}", response_model=AuthorResponse, status_code=200)
async def get_user_by_id(authorId: str, db = Depends(get_database)):
    try:
        user = await AuthorService.get_author_by_id(authorId, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.post("/", response_model=AuthorResponse, status_code=201)
async def create_user(AuthorData: AuthorCreate, db = Depends(get_database)):
    try:
        user = await AuthorService.create_author(AuthorData, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.put("/{authorId}", response_model=AuthorResponse, status_code=200)
async def update_user(authorId: str, AuthorData: AuthorUpdate, db = Depends(get_database)):
    try:
        user = await AuthorService.update_author(authorId, AuthorData, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.delete("/{authorId}", status_code=204)
async def delete_user(authorId:str, db = Depends(get_database)):
    try:
        return await AuthorService.delete_author(authorId, db)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")