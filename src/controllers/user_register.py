from src.models.repos.interfaces.users_repos import UsersReposInterface

class UserRegister:
    def __init__(self, users_repo: UsersReposInterface):
        self.users_repo = users_repo