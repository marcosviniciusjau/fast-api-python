from src.controllers.interfaces.user_finder import UserFinderInterface
from src.models.repos.interfaces.users_repos import UsersReposInterface

class UserFinder(UserFinderInterface):
    def __init__(self, users_repos: UsersReposInterface) -> None:
        self.__users_repos = users_repos

    async def find_user_by_name(self, user_name: str) -> dict:
        users = await self.__users_repos.get_users_by_name(user_name)
        return {
            "type": "USERS",
            "count": len(users),
            "atributes": users
        }