from dataclasses import dataclass


from users.user_profile.repository import UserRepository
from users.user_profile.schema import UserCreateSchema, UserLoginSchema
from users.auth.service import AuthService

@dataclass
class UserService:
    user_repository: 'UserRepository'
    auth_service: 'AuthService'


    async def create_user(self, username: str, password: str) -> UserLoginSchema:
        # Создаем объект UserCreateSchema
        user_data = UserCreateSchema(
            username=username,
            password=password
        )
        user = await self.user_repository.create_user(user_data)
        access_token = self.auth_service.generate_access_token(user_id=user.id)
        return UserLoginSchema(
            user_id=user.id,  # Убедитесь что user_id int, а не str
            access_token=access_token
        )