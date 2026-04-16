from flask import Flask, jsonify, request

from db import db
from models.warranty import Warranties

def add_warranty():
    post_data = request.form if request.form else request.get_json()

    fields = ['warranty_months', 'product_id']
    required_fields = ['warranty_months', 'product_id']

    values = {}

    for field in fields:
        field_data = post_data.get(field)

        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    new_warranty = Warranties(values['warranty_months'], values['product_id'])

    try:
        db.session.add(new_warranty)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message" : "unable to create warranty"}), 400

    query = db.session.query(Warranties).filter(Warranties.warranty_months == values['warranty_months']).first()

    warranty = {
        "warranty_id" : query.warranty_id,
        "warranty_months" : query.warranty_months,
        "product_id" : query.product_id
    }

    return jsonify({"message" : "company created", "result" : warranty}), 201

def get_all_warranties():
    query = db.session.query(Warranties).all()

    print(query)

    warranty_list = []

    for warranty in query:
        warranty_dict = {
            'warranty_id' : warranty.warranty_id,
            'warranty_months' : warranty.warranty_months
        }
        warranty_list.append(warranty_dict)

        return jsonify({"message" : "warranties found", "results" : warranty_list}), 200
    
def get_warranty_by_id(warranty_id):
    query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
    if not query:
        return jsonify({"message": f"warranty does not exist"}), 400
    
    warranty = {
            'warranty_id': query.warranty_id,
            'warranty_months': query.warranty_months
        }
    return jsonify({"message": "warranties found", "result": warranty}), 200

def update_warranty_by_id(warranty_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()
    
    query.warranty_months = post_data.get("warranty_months", query.warranty_months)
    query.product_id = post_data.get("product_id", query.product_id)
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_warranty_query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()

    warranty = {
        'warranty_id': updated_warranty_query.warranty_id,
        'warranty_months': updated_warranty_query.warranty_months,
    }

    return jsonify({"message": "warranty updated", "results": warranty}), 200

def delete_warranty_by_id(warranty_id):
    warranty_query = db.session.query(Warranties).filter(Warranties.warranty_id == warranty_id).first()

    if not warranty_query:
        return jsonify({"message": f"warranty by id {warranty_id} does not exist"}), 400    

    try:
        db.session.delete(warranty_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "warranty deleted"}), 200