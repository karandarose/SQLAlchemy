from flask import Blueprint
import controllers

wizard = Blueprint('wizard', __name__)

@wizard.route ('/wizard', methods=['POST'])
def add_wizard():
    return controllers.add_wizard()

@wizard.route ('/wizard/<wizard_id>', methods=['GET'])
def get_wizard_by_id(wizard_id):
    return controllers.get_wizard_by_id(wizard_id)

@wizard.route ('/wizards', methods=['GET'])
def get_all_wizards():
    return controllers.get_all_wizards()

@wizard.route('/wizard/<wizard_id>', methods=['PUT'])
def update_wizard_by_id(wizard_id):
    return controllers.update_wizard_by_id(wizard_id)

@wizard.route ('/wizard/delete/<wizard_id>', methods=['DELETE'])
def delete_wizard_by_id(wizard_id):
    return controllers.delete_wizard_by_id(wizard_id)

@wizard.route ('/wizard/<house>', methods=["GET"])
def get_wizard_by_house(house):
    return controllers.get_wizard_by_house(house)

@wizard.route ('/wizards/active', methods=["GET"])
def get_all_active_wizards():
    return controllers.get_all_active_wizards()

@wizard.route('/wizard/<magical_power_level>')
def get_wizard_by_magical_power_level(magical_power_level):
    return controllers.get_wizard_by_magical_power_level(magical_power_level)