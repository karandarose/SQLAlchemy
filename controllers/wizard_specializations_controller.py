from flask import request, jsonify
from db import db

from models.wizard_specializations import WizardSpecializations
from models.wizard import Wizards
from models.magical_schools import Magical_Schools
from models.spells import Spells

def create_wizard_speciality():
    post_data = request.form if request.form else request.get_json()
    
    fields = ['wizard_id', 'spell_id', 'proficiency_level', 'date_learned']
    required_fields = ['product_id', 'category_id', 'proficiency_level', 'date_learned']

    values = {}

    for field in fields:
        field_data = post_data.get(field)
        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    wizard_query = db.session.query(Wizards).filter(Wizards.wizard_id == values['wizard_id']).first()
    spell_query = db.session.query(Spells).filter(Spells.spell_id == values['spell_id']).first()

    if wizard_query and spell_query:
        wizard_query.spells.append(spell_query)

        db.session.commit()

        categories_list = []

        for spell in wizard_query.categories:
            categories_list.append({
                "spell_id": spell.spell_id,
                "spell_name": spell.spell_name,
                "incantation" : spell.incantation,
                "difficulty_level" : spell.difficulty_level,
                "spell_type" : spell.spell_type,
                "description" : spell.description
            })


        wizard = {
            'wizard_id': wizard_query.wizard_id,
            'school_id' : wizard_query.school_id,
            'wizard_name': wizard_query.wizard_name,
            'house': wizard_query.house,
            'year_enrolled': wizard_query.year_enrolled,
            'magical_power_level': wizard_query.magical_power_level,
            'active': wizard_query.active
        }

    return jsonify({"message": "wizard added to speciality list", "result": wizard}), 201
print()