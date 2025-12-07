from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Regexp

class ContactForm(FlaskForm):
    name = StringField(
        "Ваше ім'я",
        validators=[
            DataRequired(message="Ім'я обов'язкове"),
            Length(min=4, max=10, message="Довжина імені 4–10 символів")
        ]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email обов'язковий"),
            Email(message="Некоректний email")
        ]
    )

    phone = StringField(
        "Телефон",
        validators=[
            Regexp(r'^\+380\d{9}$', message="Формат телефону: +380XXXXXXXXX")
        ]
    )

    subject = SelectField(
        "Тема",
        choices=[
            ("support", "Підтримка"),
            ("feedback", "Відгук"),
            ("advert", "Реклама"),
            ("other", "Інше")
        ],
        validators=[DataRequired()]
    )

    message = TextAreaField(
        "Повідомлення",
        validators=[
            DataRequired(message="Повідомлення не може бути пустим"),
            Length(max=500, message="Максимум 500 символів")
        ]
    )

    submit = SubmitField("Відправити")

class LoginForm(FlaskForm):
    username = StringField("Username or Email", validators=[DataRequired(message="Поле обов'язкове")])
    password = PasswordField("Password", validators=[
        DataRequired(message="Поле обов'язкове"),
        Length(min=4, max=10, message="Пароль має бути від 4 до 10 символів")
    ])
    remember = BooleanField("Remember me")
    submit = SubmitField("Login")