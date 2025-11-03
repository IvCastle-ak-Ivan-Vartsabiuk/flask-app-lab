from flask import Flask, render_template, url_for
from . import app

@app.route('/')
def main():
    return render_template('resume.html', title="Резюме")

@app.route('/contacts')
def contacts():
    return render_template('contacts.html', title="Контакти")
