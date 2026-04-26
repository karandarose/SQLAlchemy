from flask import Flask, jsonify, request

from db import db
from models.books import Books
from models.magical_schools import Magical_Schools

def add_book():
    post_data = request.form if request.form else request.get_json()

    fields = ['book_id', 'school_id', 'book_title', 'author', 'subject', 'rarity_level', 'magical_properties', 'available']
    required_fields = ['school_id', 'book_title', 'available' ]

    values = {}

    for field in fields:
        field_data = post_data.get(field)

        if field_data in required_fields and not field_data:
            return jsonify({"message": f'{field} is required'}), 400
        
        values[field] = field_data

    new_book = Books(school_id=['school_id'], book_title=['book_title'], author=['author'], subject=['subject'], rarity_level=['rarity_level'], magical_properites=['magical_properties'], available=['available'])

    try:
        db.session.add(new_book)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"message" : "unable to create book {e}"}), 400

    query = db.session.query(Books).filter(Books.book_title == post_data.get('book_title')).first()

    book = {
        "book_id" : str(query.book_id),
        "school_id" : query.school_id,
        "book_title" : query.book_title,
        "author" : query.author,
        "subject" : query.subject,
        "rarity_level" : query.subject,
        "magical_properties" : query.magical_properties,
        "available" : query.available
    }

    return jsonify({"message" : "book created", "result" : book}), 201

def get_all_books():
    query = db.session.query(Books).all()

    print(query)

    book_list = []

    for book in query:
        book_dict = {
            'book_id' : book.book_id,
            'book_title' : book.book_title, 
            'author' : book.author,
            'subject' : book.subject,
            'rarity_level' : book.rarity_level,
            'magical_properties' : book.magical_properties,
            'available' : book.available
        }
        book_list.append(book_dict)

        return jsonify({"message" : "books found", "results" : book_list}), 200
    
def get_book_by_id(book_id):
    query = db.session.query(Books).filter(Books.book_id == book_id).first()
    if not query:
        return jsonify({"message": f"book does not exist"}), 400

    book = {
        "book_id" : query.book_id,
        "school_id" : query.school_id,
        "book_title" : query.book_title,
        "author" : query.author,
        "subject" : query.subject,
        "rarity_level" : query.subject,
        "magical_properties" : query.magical_properties,
        "available" : query.available
    }
    return jsonify({"message": "book found", "result": book}), 200


def update_book_by_id(book_id):
    post_data = request.form if request.form else request.get_json()
    query = db.session.query(Books).filter(Books.book_id == book_id).first()
    
    query.book_title = post_data.get("book_title", query.book_title)
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to update record"}), 400

    updated_book_query = db.session.query(Books).filter(Books.book_id == book_id).first()

    Books = {
        'book_id': updated_book_query.book_id,
        'school_id' : updated_book_query.school_id,
        'book_title': updated_book_query.book_title,
        'author' : updated_book_query.author,
        'subject' : updated_book_query.subject,
        'rarity_level' : updated_book_query.rarity_level,
        'magical_properties' : updated_book_query.magical_properties,
        'available' : updated_book_query.available

    }

    return jsonify({"message": "book updated", "results": Books}), 200

def get_all_available_books():
    query = db.session.query(Books).filter(Books.available == True)
    if not query:
        return jsonify({"message": f"no active books"}), 400
    
    book_list = []

    for book in query:
        book_dict = {
            'book_id' : book.book_id,
            'book_title' : book.book_title, 
            'author' : book.author,
            'subject' : book.subject,
            'rarity_level' : book.rarity_level,
            'magical_properties' : book.magical_properties,
            'available' : book.available
        }
        book_list.append(book_dict)

        return jsonify({"message" : "books found", "results" : book_list}), 200

def delete_book_by_id(book_id):
    book_query = db.session.query(Books).filter(Books.book_id == book_id).first()

    if not book_query:
        return jsonify({"message": f"book by id {book_id} does not exist"}), 400    

    try:
        db.session.delete(book_query)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({"message": "unable to delete record"}), 400

    return jsonify({"message": "book deleted"}), 200
