"""Formularios validados y protegidos mediante Flask-WTF."""

from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


def strip_text(value):
    return value.strip() if value else value


class LoginForm(FlaskForm):
    username = StringField(
        "Usuario", filters=[strip_text], validators=[DataRequired(), Length(max=50)]
    )
    password = PasswordField(
        "Contraseña", validators=[DataRequired(), Length(max=128)]
    )
    submit = SubmitField("Ingresar")


class RegistrationForm(FlaskForm):
    username = StringField(
        "Usuario",
        filters=[strip_text],
        validators=[DataRequired(), Length(min=3, max=50)],
    )
    password = PasswordField(
        "Contraseña", validators=[DataRequired(), Length(min=6, max=128)]
    )
    submit = SubmitField("Registrar")


class PostForm(FlaskForm):
    titulo = StringField(
        "Título",
        filters=[strip_text],
        validators=[DataRequired(), Length(max=150)],
    )
    contenido = TextAreaField(
        "Contenido",
        filters=[strip_text],
        validators=[DataRequired(), Length(max=3000)],
    )
    submit = SubmitField("Publicar con protección CSRF")


class EmptyForm(FlaskForm):
    submit = SubmitField()
