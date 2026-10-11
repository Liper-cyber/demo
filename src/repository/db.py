import psycopg2
from config import db_conf
from psycopg2.extensions import connection

def db_connect() -> connection:
    try:
        connect = psycopg2.connect(**db_conf)
        return connect
    except Exception as e:
        raise f"Ошибки при подключении базы данных {e}"