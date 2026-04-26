from flask import Blueprint
import controllers

spells = Blueprint('spells', __name__)

@spells.route ('/spell', methods=['POST'])
def add_spell():
    return controllers.add_spell()

@spells.route ('/spells', methods=['GET'])
def get_all_spells():
    return controllers.get_all_spells()

@spells.route ('/spell/<spell_id>', methods=['GET'])
def get_spell_by_id(spell_id):
    return controllers.get_spell_by_id(spell_id)

@spells.route('/spell/<spell_id>', methods=['PUT'])
def update_spell_by_id(spell_id):
    return controllers.update_spell_by_id(spell_id)

@spells.route('/spells/<difficulty_level>', methods=['GET'])
def get_spell_by_difficulty(difficulty_level):
    return controllers.get_spell_by_difficulty(difficulty_level)

@spells.route ('/spell/delete/<spell_id>', methods=['DELETE'])
def delete_spell_by_id(spell_id):
    return controllers.delete_spell_by_id(spell_id)