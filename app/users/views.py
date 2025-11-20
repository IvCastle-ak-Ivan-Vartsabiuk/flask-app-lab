from flask import render_template, request, redirect, url_for, flash, session, make_response
from . import users_bp

@users_bp.route('/resume')
def resume():
    return render_template('resume.html')

@users_bp.route("/hi/<string:name>")
def greetings(name):
    name = name.upper()
    age = request.args.get("age", type=int)
    return render_template("hi.html", name=name, age=age)


@users_bp.route("/admin")
def admin():
    to_url = url_for("users.greetings", name="administrator", age=45, _external=True)
    print(to_url)
    return redirect(to_url)


VALID_USERNAME = "admin"
VALID_PASSWORD = "12345"


@users_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # Заглушка
        if username == "admin" and password == "12345":
            session["user"] = username  # <-- ГОЛОВНЕ!
            flash("Ви успішно увійшли!", "success")
            return redirect(url_for("users.profile"))
        else:
            flash("Невірні дані", "danger")
            return redirect(url_for("users.login"))

    return render_template("login.html")

@users_bp.route("/profile", methods=["GET", "POST"])
def profile():

    if "user" not in session:
        flash("Увійдіть у систему, щоб переглянути профіль.", "warning")
        return redirect(url_for("users.login"))
    theme = request.cookies.get("theme", "light")

    response = make_response(render_template(
        "profile.html",
        user=session["user"],
        theme=theme,
        cookies=request.cookies))

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add":
            key = request.form.get("key")
            value = request.form.get("value")
            max_age = request.form.get("max_age", type=int)  # у секундах

            if key and value:
                response.set_cookie(key, value, max_age=max_age)
                flash(f"Cookie '{key}' додано!", "success")
            else:
                flash("Вкажіть і ключ, і значення для cookie!", "danger")

        elif action == "delete":
            key = request.form.get("key")
            if key:
                response.delete_cookie(key)
                flash(f"Cookie '{key}' видалено.", "info")
            else:
                flash("Вкажіть ключ cookie для видалення!", "warning")

        elif action == "delete_all":
            for key in request.cookies:
                response.delete_cookie(key)
            flash("Усі cookie видалено!", "info")

        return redirect(url_for("users.profile"))

    return response



@users_bp.route("/logout")
def logout():
    session.pop("username", None)
    flash("Ви вийшли із системи.", "info")
    return redirect(url_for("users.login"))

@users_bp.route("/set_theme/<theme>")
def set_theme(theme):
    if theme not in ["light", "dark"]:
        flash("Некоректна тема!", "danger")
        return redirect(url_for("users.profile"))

    response = make_response(redirect(url_for("users.profile")))
    response.set_cookie("theme", theme, max_age=60*60*24*30)  # зберігається 30 днів

    flash(f"Тему змінено на {theme}!", "success")
    return response