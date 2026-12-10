from abc import ABC, abstractmethod


class UsersReposInterface(ABC):
    @abstractmethod
    async def insert_users(self, user: dict)-> None: pass
         
    @abstractmethod
    async def get_user_by_name(self, name: str)-> list[dict]: pass