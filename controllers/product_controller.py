from flask import request, jsonify
from db import db

from models.product import Products
from models.category import Categories

def add_product():
    post_data = request.form if request.form else request.get_json()

    fields = ['product_name', 'description','price', 'active', 'company_id' ]
    required_fields = ['product_name', 'price', 'company_id']

    values = {}

    for field in fields:
        field_data = post_data.get(field)

        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    new_product = Products(values['product_name'], values['description'], values['price'], values['company_id'], values['active'])

    try:
        db.session.add(new_product)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message" : "unable to create product"}), 400

    query = db.session.query(Products).filter(Products.product_name == values['product_name']).first()

    company_dict = {
        'company_id': query.company.company_id,
        'company_name': query.company.company_name
    }

    product = {
        "product_id" : query.product_id,
        "product_name" : query.product_name,
        "description" : query.description,
        "price" : query.price,
        "company" : company_dict,
        "active" : query.active
    }

    return jsonify({"message" : "product created", "result" : product}), 201

def get_all_products():
    query = db.session.query(Products).all()

    print(query)

    product_list = []

    for product in query:
        product_dict = {
            'product_id' : product.product_id,
            'product_name' : product.product_name,
            'description' : product.description,
            'price' : product.price, 
            'company_id' : product.company_id,
            'active' : product.active
        }
        product_list.append(product_dict)

        return jsonify({"message" : "products found", "results" : product_list}), 200


def get_product_by_id(product_id):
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
        'company_id': query.company.company_id,
        'company_name': query.company.company_name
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


def update_product_by_id(product_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Products).filter(Products.product_id == product_id).first()
    
    query.product_name = post_data.get("product_name", query.product_name)
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_product_query = db.session.query(Products).filter(Products.product_id == product_id).first()

    product = {
        'product_id': updated_product_query.product_id,
        'product_name': updated_product_query.product_name,
        'description' : updated_product_query.description,
        'price' : updated_product_query.price,
        'active' : updated_product_query.active,
    }

    return jsonify({"message": "product updated", "results": product}), 200

def delete_product_by_id(product_id):
    product_query = db.session.query(Products).filter(Products.product_id == product_id).first()

    if not product_query:
        return jsonify({"message": f"product by id {product_id} does not exist"}), 400    

    try:
        db.session.delete(product_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "product deleted"}), 200

def get_product_by_company_id(company_id):
    query = db.session.query(Products).filter(Products.company_id == company_id).first()
    if not query:
        return jsonify({"message": f"product does not exist"}), 400

    categories_list = []

    for category in query.categories:
        categories_list.append({
            "category_id": category.category_id,
            "category_name": category.category_name
        })

    company_dict = {
        'company_id': query.company.company_id,
        'company_name': query.company.company_name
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

def get_all_active_products():
    query = db.session.query(Products).filter(Products.active == True)
    if not query:
        return jsonify({"message": f"no active products"}), 400
    
    product_list = []

    for product in query:
        product_dict = {
            'product_id' : product.product_id,
            'product_name' : product.product_name,
            'description' : product.description,
            'price' : product.price, 
            'company_id' : product.company_id,
            'active' : product.active
        }
        product_list.append(product_dict)

        return jsonify({"message" : "products found", "results" : product_list}), 200
