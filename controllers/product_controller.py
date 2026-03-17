from flask import request, jsonify
from db import db

from models.product import Products
from models.category import Categories

def get_product(product_id):
    query = db.session.query(Products).filter(Products.product_id == product_id).first()
    if not query:
        return jsonify({"message": f"product does not exist"}), 400

    categories_list = []

    for category in query.categories:
        categories_list.append({
            "category_id": category.category_id,
            "category_name": category.category_name
        })

    company_dict = {
        'company_id': query.companies.company_id,
        'company_name': query.companies.company_name
    }

    if query.warranty:
        warranty_dict = {
            'warranty_id': query.warranty.warranty_id,
            'warranty_months': query.warranty.warranty_months
        }
    else:
        warranty_dict = {}

    product = {
        'product_id': query.product_id,
        'product_name': query.product_name,
        'description': query.description,
        'price': query.price,
        'active': query.active,
        'company': company_dict,
        'warranty': warranty_dict,
        'categories': categories_list,
    }

    return jsonify({"message": "product found", "result": product}), 200

def get_product_by_id(product_id):
    product = db.session.query(Products).filter(Products.product_id == product_id).first()
    if not product:
        return jsonify({"message": f"product does not exist"}), 400

    print(product)

    company_dict = {
        'company_id': product.company.company_id,
        'company_name': product.company.company_name
    }

    if query.warranty:
        warranty_dict = {
            'warranty_id': product.warranty.warranty_id,
            'warranty_months': product.warranty.warranty_months
        }
    else:
        warranty_dict = {}

    product = {
        'product_id': product.product_id,
        'product_name': product.product_name,
        'description': product.description,
        'price': product.price,
        'active': product.active,
        'company': company_dict,
        'warranty': warranty_dict
    }

    return jsonify({"message": "product found", "results": product}), 200

