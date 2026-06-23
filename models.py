"""Acceso a datos mediante consultas SQL parametrizadas."""

from db import database_cursor


def find_user_by_username(username):
    with database_cursor(dictionary=True) as cursor:
        cursor.execute(
            "SELECT id, username, password FROM usuarios WHERE username = %s",
            (username,),
        )
        return cursor.fetchone()


def create_user(username, password_hash):
    with database_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO usuarios (username, password) VALUES (%s, %s)",
            (username, password_hash),
        )


def list_posts():
    with database_cursor(dictionary=True) as cursor:
        cursor.execute(
            """
            SELECT p.*, u.username
            FROM publicaciones p
            JOIN usuarios u ON u.id = p.autor_id
            ORDER BY p.id DESC
            """
        )
        return cursor.fetchall()


def create_post(title, content, author_id):
    with database_cursor(commit=True) as cursor:
        cursor.execute(
            """
            INSERT INTO publicaciones (titulo, contenido, autor_id)
            VALUES (%s, %s, %s)
            """,
            (title, content, author_id),
        )


def delete_owned_post(post_id, author_id):
    with database_cursor(commit=True) as cursor:
        cursor.execute(
            "DELETE FROM publicaciones WHERE id = %s AND autor_id = %s",
            (post_id, author_id),
        )
