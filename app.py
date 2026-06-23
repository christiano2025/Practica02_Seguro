"""Proyecto B: autenticación y publicaciones con controles de seguridad."""

from functools import wraps

import bleach
import mysql.connector
from flask import Flask, flash, redirect, render_template, session, url_for
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect

from config import Config
from forms import EmptyForm, LoginForm, PostForm, RegistrationForm
from models import (
    create_post,
    create_user,
    delete_owned_post,
    find_user_by_username,
    list_posts,
)


app = Flask(__name__)
app.config.from_object(Config)
bcrypt = Bcrypt(app)
csrf = CSRFProtect(app)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Inicie sesión para continuar.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def clean(value, maximum):
    return bleach.clean(value, tags=[], attributes={}, strip=True)[:maximum]


def create_demo_user():
    if find_user_by_username("demo") is None:
        password_hash = bcrypt.generate_password_hash("demo123").decode("utf-8")
        create_user("demo", password_hash)


@app.context_processor
def global_forms():
    return {"logout_form": EmptyForm()}


@app.route("/")
def index():
    return redirect(url_for("dashboard") if "user_id" in session else url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = find_user_by_username(form.username.data)
        if user and bcrypt.check_password_hash(user["password"], form.password.data):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("dashboard"))
        flash("Credenciales incorrectas.", "danger")
    return render_template("login.html", form=form)


@app.route("/registro", methods=["GET", "POST"])
def registro():
    form = RegistrationForm()
    if form.validate_on_submit():
        password_hash = bcrypt.generate_password_hash(form.password.data).decode("utf-8")
        try:
            create_user(form.username.data, password_hash)
            flash("Cuenta creada de forma segura.", "success")
            return redirect(url_for("login"))
        except mysql.connector.IntegrityError:
            flash("Ese usuario ya existe.", "danger")
    return render_template("registro.html", form=form)


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        publicaciones=list_posts(),
        post_form=PostForm(),
        delete_form=EmptyForm(),
    )


@app.route("/publicaciones/nueva", methods=["POST"])
@login_required
def nueva_publicacion():
    form = PostForm()
    if not form.validate_on_submit():
        flash("Revise el título y el contenido.", "danger")
        return redirect(url_for("dashboard"))

    title = clean(form.titulo.data, 150)
    content = clean(form.contenido.data, 3000)
    if not title or not content:
        flash("Título y contenido son obligatorios.", "danger")
        return redirect(url_for("dashboard"))

    create_post(title, content, session["user_id"])
    flash("Publicación guardada.", "success")
    return redirect(url_for("dashboard"))


@app.route("/publicaciones/<int:post_id>/eliminar", methods=["POST"])
@login_required
def eliminar_publicacion(post_id):
    form = EmptyForm()
    if form.validate_on_submit():
        delete_owned_post(post_id, session["user_id"])
        flash("Publicación eliminada si le pertenecía.", "info")
    return redirect(url_for("dashboard"))


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    form = EmptyForm()
    if form.validate_on_submit():
        session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    with app.app_context():
        create_demo_user()
    app.run(host="127.0.0.1", port=5001, debug=False)
