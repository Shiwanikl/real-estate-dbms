import os

import mysql.connector

_DB_CONFIG_OVERRIDE = {}


def set_db_config(host: str, user: str, password: str, database: str, port: int) -> None:
    global _DB_CONFIG_OVERRIDE
    _DB_CONFIG_OVERRIDE = {
        "host": host,
        "user": user,
        "password": password,
        "database": database,
        "port": port,
    }


def get_connection():
    cfg = _DB_CONFIG_OVERRIDE or {
        "host": os.getenv("DB_HOST", "localhost"),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "project_db"),
        "port": int(os.getenv("DB_PORT", "3306")),
    }
    return mysql.connector.connect(
        host=cfg["host"],
        user=cfg["user"],
        password=cfg["password"],
        database=cfg["database"],
        port=int(cfg["port"]),
    )
