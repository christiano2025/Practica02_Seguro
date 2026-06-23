"""Conexión y manejo seguro de recursos de MySQL."""

from contextlib import contextmanager

import mysql.connector
from flask import current_app


def get_db():
    return mysql.connector.connect(
        host=current_app.config["DB_HOST"],
        port=current_app.config["DB_PORT"],
        user=current_app.config["DB_USER"],
        password=current_app.config["DB_PASSWORD"],
        database=current_app.config["DB_NAME"],
    )


@contextmanager
def database_cursor(*, dictionary=False, commit=False):
    connection = get_db()
    cursor = connection.cursor(dictionary=dictionary)
    try:
        yield cursor
        if commit:
            connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()
