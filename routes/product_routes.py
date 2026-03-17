from flask import Blueprint
import controllers

product = Blueprint('product', __name__)

@product.route ('/product/<product_id>', methods=['GET'])
def get_product_by_id(product_id):
    return controllers.get_product_by_id(product_id)