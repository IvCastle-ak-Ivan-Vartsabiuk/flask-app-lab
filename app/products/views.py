from flask import render_template
from . import products_bp


@products_bp.route('/')
def product_list():
    products = [
        {"name": "Ноутбук", "price": 1200},
        {"name": "Смартфон", "price": 800},
        {"name": "Навушники", "price": 150},
    ]
    return render_template("products.html", products=products, title="Список продуктів")


@products_bp.route('/<string:product_name>')
def product_detail(product_name):
    return render_template("products_detail.html", product_name=product_name.title())
