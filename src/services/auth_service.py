from src.repository.users_repository import UsersRepository
from src.models.users import User


def authenticate(login: str) -> "User | None":
    """Авторизация только по логину, указанному в списке пользователей системы.

    Пароль не требуется. Возвращает объект User (с ролью) при успехе,
    иначе None.
    """
    if login is None or not login.strip():
        return None
    return UsersRepository().get_user_by_login(login.strip())