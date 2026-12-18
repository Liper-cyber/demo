from src.repository.db import db_connect
from src.models.users import User


class UsersRepository:
    def get_user_by_login(self , login):
        """Найти пользователя по логину (вход только по логину, без пароля).

        Возвращает объект User с заполненной ролью или None, если такого
        пользователя нет в списке пользователей системы.
        """
        conn = db_connect()
        try:
            sql = """SELECT user_id , login , last_name , first_name , middle_name , role_name
                     FROM users
                     WHERE login = %s"""
            with conn.cursor() as cur:
                cur.execute(sql , (login,))
                row = cur.fetchone()
        finally:
            conn.close()

        if row is None:
            return None

        user = User(
            user_id = row[0],
            login = row[1],
            last_name = row[2],
            first_name = row[3],
            middle_name = row[4]
        )
        user.role_name = row[5]
        return user