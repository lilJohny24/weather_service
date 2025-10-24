from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from dependency import get_user_service, get_current_user
from users.user_profile.schema import UserLoginSchema, UserCreateSchema
from users.user_profile.service import UserService

router = APIRouter(prefix='/user', tags=['user'])

@router.post('', response_model=UserLoginSchema)
async def create_user(
    body: UserCreateSchema, 
    user_service: Annotated[UserService, Depends(get_user_service)]
):
    return await user_service.create_user(body.username, body.password)

@router.get(
    '/me',
    summary='Get current user profile',
    description='Get detailed information about current user (requires authentication)'
)
async def get_current_user_profile(
    current_user: Annotated[dict, Depends(get_current_user)],
    user_service: Annotated[UserService, Depends(get_user_service)]
):
    user = await user_service.user_repository.get_user(current_user["user_id"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "user_id": user.id,
        "username": user.username,
        "email": user.email,
        "name": user.name
    }