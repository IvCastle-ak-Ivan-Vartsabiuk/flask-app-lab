from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, DateTimeLocalField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length
from datetime import datetime

post_categories = [('news', 'News'), ('publication', 'Publication'), ('tech', 'Tech'), ('other', 'Other')]

class PostForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(max=150)])
    content = TextAreaField('Content', validators=[DataRequired()])
    enabled = BooleanField('Enabled', default=True)
    publish_date = DateTimeLocalField('Publish Date', format='%Y-%m-%dT%H:%M', default=datetime.utcnow)
    category = SelectField('Category', choices=post_categories, default='other')
    submit = SubmitField('Submit')
