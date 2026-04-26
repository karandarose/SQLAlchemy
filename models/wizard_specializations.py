import uuid
from sqlalchemy.dialects.postgresql import UUID

from db import db


class WizardSpecializations(db.Model):
    __tablename__ = "WizardSpecializations"

    wizard_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Wizards.wizard_id"), primary_key=True, nullable=False)
    spell_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Spells.spell_id"), primary_key=True, nullable=False)
    proficiency_level = db.Column(db.Float())
    date_learned = db.Column(db.DateTime())

    wizard = db.relationship("Wizards", back_populates='spells')
    spell = db.relationship("Spells", back_populates='wizards')


    def __init__(self, spell_name, incantation, difficulty_level, spell_type, description):
        self.spell_name = spell_name
        self.incantation = incantation
        self.difficulty_level = difficulty_level
        self.spell_type = spell_type
        self.description = description