from flask import Flask, jsonify, request

from db import db
from models.spells import Spells
from models.wizard_specializations import WizardSpecializations

def add_spell():
    post_data = request.form if request.form else request.get_json()

    fields = ['spell_id', 'spell_name', 'incantation', 'difficulty_level', 'spell_type', 'description']
    required_fields = ['spell_name']

    values = {}

    for field in fields:
        field_data = post_data.get(field)

        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    new_spell = Spells(values['spell_name'], values['incantation'], values['difficulty_level'], values['spell_type'], values['description'])

    try:
        db.session.add(new_spell)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message" : "unable to create spell"}), 400

    query = db.session.query(Spells).filter(Spells.spell_name == values['spell_name']).first()

    spell = {
        "spell_id" : query.spell_id,
        "spell_name" : query.spell_name,
        "incantation" : query.incantation,
        "difficulty_level" : query.difficulty_level,
        "spell_type" : query.spell_type,
        "description" : query.description
    }

    return jsonify({"message" : "spell created", "result" : spell}), 201

def get_all_spells():
    query = db.session.query(Spells).all()

    print(query)

    spells_list = []

    for spells in query:
        spells_dict = {
            'spell_id' : spells.spell_id,
            'spell_name' : spells.spell_name, 
            'incantation' : spells.incantation,
            'difficulty_level' : spells.difficulty_level,
            'spell_type' : spells.spell_type,
            'description' : spells.description
        }
        spells_list.append(spells_dict)

        return jsonify({"message" : "spells found", "results" : spells_list}), 200
    
def get_spell_by_id(spell_id):
    query = db.session.query(Spells).filter(Spells.spell_id == spell_id).first()
    if not query:
        return jsonify({"message": f"spell does not exist"}), 400
    
    spell = {
            'spell_id': query.spell_id,
            'spell_name': query.spell_name,
            'incantation' : query.incantation,
            'difficulty_level' : query.difficulty_level,
            'spell_type' : query.spell_type,
            'description' : query.description
        }
    return jsonify({"message": "spells found", "result": spell}), 200

def update_spell_by_id(spell_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Spells).filter(Spells.spell_id == spell_id).first()
    
    query.spell_id = post_data.get("spell_id", query.spell_id)

    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_spell_query = db.session.query(Spells).filter(Spells.spell_id == spell_id).first()

    spell = {
        'spell_id': updated_spell_query.spell_id,
        'spell_name': updated_spell_query.spell_name,
        'incantation' : update_spell_by_id.incantation,
        'difficulty_level' : update_spell_by_id.difficulty_level,
        'spell_type' : update_spell_by_id.spell_type,
        'description' : update_spell_by_id.description
    }

    return jsonify({"message": "spell updated", "results": spell}), 200

def delete_spell_by_id(spell_id):
    spell_query = db.session.query(Spells).filter(Spells.spell_id == spell_id).first()

    if not spell_query:
        return jsonify({"message": f"spell by id {spell_id} does not exist"}), 400    

    try:
        db.session.delete(spell_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "spell deleted"}), 200