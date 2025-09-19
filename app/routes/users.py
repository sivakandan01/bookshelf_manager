from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.services.users import UserService
from app.database import get_database
from app.schemas.users import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users")

@router.get("/", response_model=List[UserResponse], status_code=200)
async def get_users(db = Depends(get_database)):
    try:
        users = await UserService.get_all_users(db)
        return users
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.get("/{userId}", response_model=UserResponse, status_code=200)
async def get_user_by_id(userId: str, db = Depends(get_database)):
    try:
        user = await UserService.get_user_by_id(userId, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(userData: UserCreate, db = Depends(get_database)):
    try:
        user = await UserService.create_user(userData, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")

@router.put("/{userId}", response_model=UserResponse, status_code=200)
async def update_user(userId: str, userData: UserUpdate, db = Depends(get_database)):
    try:
        user = await UserService.update_user(userId, userData, db)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
            raise HTTPException(status_code=500, detail="Internal server Error")

@router.delete("/{userId}", status_code=204)
async def delete_user(userId:str, db = Depends(get_database)):
    try:
        return await UserService.delete_user(userId, db)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server Error")