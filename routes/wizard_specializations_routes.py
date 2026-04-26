from flask import Blueprint
import controllers

wizard_speciality = Blueprint('wizard_speciality', __name__)

@wizard_speciality.route ('/wizard_speciality', methods=['POST'])
def create_product_category():
    return controllers.create_wizard_speciality()
