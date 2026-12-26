'''
import mysql.connector
from mysql.connector import MySQLConnection
from border.infrastructure.config import get_setting

def conectar() -> MySQLConnection:
    # Abre conexão; quem chamar deve fechá-la
    required = ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD")
    settings = {key: get_setting(key) for key in required}
    missing = [key for key, value in settings.items() if value is None]
    if missing:
        raise RuntimeError("Configuração ausente no .env: " + ", ".join(missing))
    return mysql.connector.connect(
        host=settings["DB_HOST"],
        port=int(get_setting("DB_PORT", "3306") or "3306"),
        database=settings["DB_NAME"],
        user=settings["DB_USER"],
        password=settings["DB_PASSWORD"],
        connection_timeout=5,
    )

    # Será ajeitado mais tarde
'''