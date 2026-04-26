from flask import Blueprint
import controllers

magical_schools = Blueprint('magical_schools', __name__)

@magical_schools.route('/school', methods=['POST'])
def add_school():
    return controllers.add_school()

@magical_schools.route ('/schools', methods=['GET'])
def get_all_schools():
    return controllers.get_all_schools()

@magical_schools.route ('/school/<school_id>', methods=['GET'])
def get_school_by_id(school_id):
    return controllers.get_school_by_id(school_id)

@magical_schools.route('/school/<school_id>', methods=['PUT'])
def update_school_by_id(school_id):
    return controllers.update_school_by_id(school_id)

@magical_schools.route ('/school/delete/<school_id>', methods=['DELETE'])
def delete_school_by_id(school_id):
    return controllers.delete_school_by_id(school_id)