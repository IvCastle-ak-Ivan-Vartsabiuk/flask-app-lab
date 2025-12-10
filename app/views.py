from flask import render_template, request, redirect, url_for, flash, Blueprint
from app import db
from app.products.forms import PostForm
from app.products.models import Post

main = Blueprint("main", __name__)

@main.route('/post/create', methods=['GET', 'POST'])
def create_post():
    form = PostForm()

    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            category=form.category.data,
            posted=form.publish_date.data,
            is_active=form.enabled.data
        )
        db.session.add(post)
        db.session.commit()
        flash("Post added successfully", "success")
        return redirect(url_for('main.list_posts'))  # редірект після створення

    return render_template('add_post.html', form=form)


"""from flask import render_template, request, flash, redirect, url_for, session
from . import app
from .forms import ContactForm, LoginForm

# --- Головна ---
@app.route('/')
def main():
    return render_template('resume.html', title="Резюме")

# --- Контактна форма ---
@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    form = ContactForm()
    if form.validate_on_submit():
        flash(f"Повідомлення надіслано! Дякуємо, {form.name.data}.", "success")
        return redirect(url_for('contacts'))  # PRG
    if request.method == "POST":
        flash("Форма містить помилки, перевірте дані.", "danger")
    return render_template("contacts.html", title="Контакти", form=form)

# --- Логін ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        session['username'] = form.username.data
        session['remember'] = form.remember.data
        flash(f"Ви увійшли як {form.username.data}.", "success")
        return redirect(url_for('main'))
    if request.method == "POST":
        flash("Помилка автентифікації. Перевірте дані.", "danger")
    return render_template("login.html", form=form, title="Вхід")

@app.route('/logout')
def logout():
    session.clear()
    flash("Ви вийшли з системи.", "info")
    return redirect(url_for('login'))
    """
