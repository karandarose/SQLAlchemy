import uuid
from sqlalchemy.dialects.postgresql import UUID

from db import db
from models.magical_schools import Magical_Schools

class Books(db.Model):
    __tablename__ = "Books"

    book_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    school_id = db.Column(UUID(as_uuid=True), db.ForeignKey("Magical_Schools.school_id"), nullable=False)
    book_title = db.Column(db.String(), nullable=False)
    author = db.Column(db.String())
    subject = db.Column(db.String())
    rarity_level = db.Column(db.Integer())
    magical_properites = db.Column(db.String())
    available = db.Column(db.Boolean(), default=True)

    school = db.relationship('Magical_Schools', back_populates='books', cascade='all')

    def __init__(self, school_id, book_title, author, subject, rarity_level, magical_properites, available):
        self.school_id = school_id
        self.book_title = book_title
        self.author = author
        self.subject = subject
        self.rarity_level = rarity_level
        self.magical_properites = magical_properites
        self.available = available