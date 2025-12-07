from flask import Flask
from .users import users_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config.from_pyfile("../config.py", silent=True)

from .views import *

from . import views


from .users import users_bp
from .products import products_bp
app.register_blueprint(users_bp)
app.register_blueprint(products_bp)
