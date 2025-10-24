from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from typing import Annotated

from dependency import get_auth_service, get_current_user
from users.user_profile.schema import UserLoginSchema, UserCreateSchema
from users.auth.service import AuthService
from exception import UserNotFoundException, UserNotCorrectPasswordException

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post(
    '/login',
    response_model=UserLoginSchema,
    responses={
        401: {"description": "Invalid credentials"},
        404: {"description": "User not found"}
    }
)
async def login(
    body: UserCreateSchema,
    auth_service: Annotated[AuthService, Depends(get_auth_service)]
):
    try:
        return await auth_service.login(body.username, body.password)
    except UserNotFoundException:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    except UserNotCorrectPasswordException:
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )
    

@router.get(
    '/login/google',
    response_class=RedirectResponse
)
async def google_login(
    auth_service: Annotated[AuthService, Depends(get_auth_service)]
):
    redirect_url = auth_service.get_google_redirect_url()
    return RedirectResponse(redirect_url)


@router.get(
    '/google',
)
async def google_auth(
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    code: str
):
    return await auth_service.google_auth(code=code)


@router.get(
    '/login/yandex',
    response_class=RedirectResponse
)
async def yandex_login(
    auth_service: Annotated[AuthService, Depends(get_auth_service)]
):
    redirect_url = auth_service.get_yandex_redirect_url()
    return RedirectResponse(redirect_url)


@router.get(
    '/yandex'
)
async def yandex_auth(
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    code: str
):
    return await auth_service.yandex_auth(code=code)

@router.get(
    '/verify',
    summary='Verify token',
    description='Verify if the access token is valid'
)
async def verify_token(current_user: Annotated[dict, Depends(get_current_user)]):
    return {
        "valid": True,
        "user_id": current_user["user_id"],
        "message": "Token is valid"
    }

@router.get(
    '/me',
    summary='Get current user info',
    description='Get information about currently authenticated user'
)
async def get_me(
    current_user: Annotated[dict, Depends(get_current_user)],
    auth_service: Annotated[AuthService, Depends(get_auth_service)]
):
    user = await auth_service.user_repository.get_user(current_user["user_id"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "user_id": user.id,
        "email": user.email,
        "name": user.name,
        "username": user.username
    }