from flask import request, jsonify
from db import db

from models.wizard import Wizards
from models.magical_schools import Magical_Schools
from models.wizard_specializations import WizardSpecializations

def add_wizard():
    post_data = request.form if request.form else request.get_json()

    fields = ['wizard_id', 'school_id','wizard_name', 'house', 'year_enrolled', 'magical_power_level', 'active' ]
    required_fields = ['school_id', 'wizard_name', 'active']

    values = {}

    for field in fields:
        field_data = post_data.get(field)

        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    new_wizard = Wizards(values['wizard_id'], values['school_id'], values['wizard_name'], values['house'], values['year_enrolled'], values['magical_power_level'], values['active'])

    try:
        db.session.add(new_wizard)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message" : "unable to create wizard"}), 400

    query = db.session.query(Wizards).filter(Wizards.wizard_name == values['wizard_name']).first()


    wizard = {
        "wizard_id" : query.wizard_id,
        "school_id" : query.school_id,
        "wizard_name" : query.wizard_name,
        "house" : query.house,
        "year_enrolled" : query.year_enrolled,
        "magical_power_level" : query.magical_power_level,
        "active" : query.active
    }

    return jsonify({"message" : "wizard created", "result" : wizard}), 201

def get_all_wizards():
    query = db.session.query(Wizards).all()

    print(query)

    wizard_list = []

    for wizard in query:
        wizard_dict = {
            'wizard_id' : wizard.wizard_id,
            'school_id' : wizard.school_id,
            'wizard_name' : wizard.wizard_name,
            'house' : wizard.house,
            'year_enrolled' : wizard.year_enrolled, 
            'magical_power_level' : wizard.magical_power_level,
            'active' : wizard.active
        }
        wizard_list.append(wizard_dict)

        return jsonify({"message" : "wizards found", "results" : wizard_list}), 200


def get_wizard_by_id(wizard_id):
    query = db.session.query(Wizards).filter(Wizards.wizard_id == wizard_id).first()
    if not query:
        return jsonify({"message": f"wizard does not exist"}), 400

    wizard_list = []

    for wizard in query.wizard:
        wizard_list.append({
            "wizard_id": wizard.wizard_id,
            "school_id" : wizard.school_id,
            "wizard_name": wizard.wizard_name,
            "house" : wizard.house,
            "year_enrolled" : wizard.year_enrolled,
            "magical_power_level" : wizard.magical_power_level,
            "active" : wizard.active
        })


    return jsonify({"message": "wizard found", "result": wizard}), 200


def update_wizard_by_id(wizard_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Wizards).filter(Wizards.wizard_id == wizard_id).first()
    
    query.wizard_name = post_data.get("wizard_name", query.wizard_name)
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_wizard_query = db.session.query(Wizards).filter(Wizards.wizard_id == wizard_id).first()

    wizard = {
        'wizard_id': updated_wizard_query.wizard_id,
        'school_id' : update_wizard_by_id.school_id,
        'house': updated_wizard_query.house,
        'year_enrolled' : updated_wizard_query.year_enrolled,
        'magical_power_level' : updated_wizard_query.magical_power_level,
        'active' : updated_wizard_query.active,
    }

    return jsonify({"message": "wizard updated", "results": wizard}), 200

def delete_wizard_by_id(wizard_id):
    wizard_query = db.session.query(Wizards).filter(Wizards.wizard_id == wizard_id).first()

    if not wizard_query:
        return jsonify({"message": f"wizard by id {wizard_id} does not exist"}), 400    

    try:
        db.session.delete(wizard_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "wizard deleted"}), 200

def get_wizard_by_house(house):
    query = db.session.query(Wizards).filter(Wizards.house == house).first()
    if not query:
        return jsonify({"message": f"wizard house does not exist"}), 400


    wizard = {
        'wizard_id': query.wizard_id,
        'school_id' : query.school_id,
        'wizard_name': query.wizard_name,
        'house': query.house,
        'year_enrolled': query.year_enrolled,
        'magical_power_level': query.magical_power_level,
        'active': query.active
    }

    return jsonify({"message": "wizard found", "result": wizard}), 200

def get_all_active_wizards():
    query = db.session.query(Wizards).filter(Wizards.active == True)
    if not query:
        return jsonify({"message": f"no active wizards"}), 400
    
    wizard_list = []

    for wizard in query:
        wizard_dict = {
            'wizard_id' : wizard.wizard_id,
            'school_id' : wizard.school_id,
            'wizard_name' : wizard.wizard_name,
            'house' : wizard.house,
            'year_enrolled' : wizard.year_enrolled, 
            'magical_power_level' : wizard.magical_power_level,
            'active' : wizard.active
        }
        wizard_list.append(wizard_dict)

        return jsonify({"message" : "wizards found", "results" : wizard_list}), 200

def get_wizard_by_magical_power_level(magical_power_level):
    query = db.session.query(Wizards).filter(Wizards.magical_power_level == magical_power_level).first()
    if not query:
        return jsonify({"message": f"wizard does not exist"}), 400


    wizard = {
        'wizard_id': query.wizard_id,
        'school_id' : query.school_id,
        'wizard_name': query.wizard_name,
        'house': query.house,
        'year_enrolled': query.year_enrolled,
        'magical_power_level': query.magical_power_level,
        'active': query.active
    }

    return jsonify({"message": "wizard found", "result": wizard}), 200