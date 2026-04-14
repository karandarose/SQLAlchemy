from flask import Blueprint
import controllers

product_category = Blueprint('product_category', __name__)

@product_category.route ('/product_category', methods=['POST'])
def create_product_category():
    return controllers.create_product_category()
