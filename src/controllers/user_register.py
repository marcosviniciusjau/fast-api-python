from src.controllers.interfaces.user_register import UserRegisterInterface

from src.errors.types.bad_request import HttpBadRequestError
from src.models.repos.interfaces.users_repos import UsersReposInterface

class UserRegister(UserRegisterInterface):
    def __init__(self, users_repo: UsersReposInterface):
        self.__users_repo = users_repo

    async def register_user(self, user_data: dict) -> dict:
        self.__validate_user_data(user_data)
        await self.__registry_user(user_data)
        return self.__format__response(user_data)
    
    def __validate_user_data(self, user_data: dict) -> None:
        age = user_data["age"]
        uf = user_data["uf"]
        if uf not in ["MG", "BA", "CE", "SC", "MT"]:
            raise HttpBadRequestError("Estado inválido para cadastro")

        if age < 0 or age > 120:
            raise HttpBadRequestError("Idade inválida para cadastro")

    async def __registry_user(self, user_data: dict) -> None:
        await self.__users_repo.insert_users(user_data)


    def __format__response(self, user_data: dict) -> dict:
        return {
            "type": "USERS",
            "count": 1,
            "attributes": user_data
        }