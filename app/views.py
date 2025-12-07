from flask import render_template, request, flash, redirect, url_for, session
from . import app
from .forms import ContactForm, LoginForm
import logging

# --- Головна ---
@app.route('/')
def main():
    return render_template('resume.html', title="Резюме")


# --- Контактна форма ---
@app.route('/contacts', methods=['GET', 'POST'])
def contacts():
    form = ContactForm()
    if form.validate_on_submit():
        logging.basicConfig(filename='contact.log', level=logging.INFO,
                            format='%(asctime)s - %(message)s')
        logging.info(
            f"Повідомлення від {form.name.data} ({form.email.data}): "
            f"{form.subject.data} - {form.message.data}"
        )
        flash(f"Повідомлення надіслано! Дякуємо, {form.name.data}.", "success")
        return redirect(url_for('contacts'))  # PRG
    if request.method == "POST":
        flash("Форма містить помилки, перевірте дані.", "danger")
    return render_template("contacts.html", title="Контакти", form=form)


# --- Логін ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # POST і валідна форма
    if form.validate_on_submit():
        session['username'] = form.username.data
        session['remember'] = form.remember.data
        flash(f"Ви увійшли як {form.username.data}.", "success")
        return redirect(url_for('users.profile'))  # PRG

    # POST і невалідна форма
    if request.method == "POST":
        flash("Помилка автентифікації. Перевірте дані.", "danger")

    # GET або будь-який інший випадок
    return render_template("login.html", form=form, title="Вхід")

@app.route('/logout')
def logout():
    session.clear()
    flash("Ви вийшли з системи.", "info")
    return redirect(url_for('login'))

