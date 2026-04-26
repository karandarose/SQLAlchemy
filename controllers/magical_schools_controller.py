from flask import request, jsonify

from db import db
from models.magical_schools import Magical_Schools
from models.wizard import Wizards
from models.books import Books

def add_school():
    post_data = request.form if request.form else request.get_json()

    fields = ['school_name', 'location', 'founded_year', 'headmaster']
    required_fields = ['school_name', 'location', 'founded_year', 'headmaster']

    values = {}

    for field in fields:
        field_data = post_data.get(field)
    
    if field in required_fields and not field_data:
        return jsonify({"message": f'{field} is required'}), 400
    

    values[field] = field_data

    new_school = Magical_Schools(school_name=['school_name'], location=["location"], founded_year=['founded_year'], headmaster=["headmaster"])

    try:
        db.session.add(new_school)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": "Database error", "error": str(e)}), 400

    query = db.session.query(Magical_Schools).filter(Magical_Schools.school_name == values['school_name']).first()

    school = {
        'school_id' : str(query.school_id),
        'school_name' : query.school_name,
        'location' : query.location,
        'founded_year' : int(query.founded_year),
        'headmaster' : query.headmaster
    }

    return jsonify({"message": "school created", "result": school}), 201

def get_all_schools():
    query = db.session.query(Magical_Schools).all()

    print(query)

    school_list = []

    for school in query:
        school_dict = {
            'school_id' : school.school_id,
            'school_name' : school.school_name,
            'location' : school.location,
            'founded_year' : school.founded_year,
            'headmaster' : school.headmaster
        }
        school_list.append(school_dict)

        return jsonify({"message" : "schoool found", "results" : school_list}), 200
    
def get_school_by_id(school_id):
    query = db.session.query(Magical_Schools).filter(Magical_Schools.school_id == school_id).first()
    if not query:
        return jsonify({"message": f"school does not exist"}), 400
    
    schools_dict = {
            'school_id' : query.school_id,
            'school_name' : query.school_name,
            'location' : query.location, 
            'founded_year' : query.founded_year,
            'headmaster' : query.headmaster
        }
    return jsonify({"message": "school found", "result": schools_dict}), 200

def update_school_by_id(school_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Magical_Schools).filter(Magical_Schools.school_id == school_id).first()
    
    query.school_name = post_data.get("school_name", query.school_name)
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_school_query = db.session.query(Magical_Schools).filter(Magical_Schools.school_id == school_id).first()

    school = {
        'school_id': updated_school_query.school_id,
        'school_name': updated_school_query.school_name,
        'location' :update_school_by_id.location,
        'founded_year' : update_school_by_id.founded_year,
        'headmaster': update_school_by_id.headmaster
    }

    return jsonify({"message": "school updated", "results": school}), 200

def delete_school_by_id(school_id):
    school_query = db.session.query(Magical_Schools).filter(Magical_Schools.school_id == school_id).first()

    if not school_query:
        return jsonify({"message": f"school by id {school_id} does not exist"}), 400    

    try:
        db.session.delete(school_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "school deleted"}), 200