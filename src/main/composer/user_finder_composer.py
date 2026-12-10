from src.models.repos.users_repos import UsersRepository
from src.controllers.user_finder import UserFinder
from src.views.user_finder_view import UserFinderView

def user_finder_composer():
    model = UsersRepository()
    controller = UserFinder(model)
    view = UserFinderView(controller)
    return view