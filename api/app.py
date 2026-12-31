from flask import Flask, jsonify, request
from flasgger import Swagger
from business.contact_service import ContactService
from data_access.sqlite_contact_repository import SQLiteContactRepository

app = Flask(__name__)
swagger = Swagger(app, template_file="swagger.yml")

repository = SQLiteContactRepository()
contact_service = ContactService(repository)


@app.route("/api/contacts", methods=["GET"])
def get_contacts():

    contacts = contact_service.get_all_contacts()

    if not contacts:
        return jsonify({
            "success": True,
            "message": "هیچ مخاطبی ثبت نشده است.",
            "data": []
        }), 200

    contacts_list = []

    for contact in contacts:
        contacts_list.append({
            "id": contact[0],
            "first_name": contact[1],
            "last_name": contact[2],
            "phone_number": contact[3],
            "alternative_phone": contact[4],
            "email": contact[5],
            "address": contact[6],
            "description": contact[7]
        })

    return jsonify({
        "success": True,
        "message": "فهرست مخاطبان دریافت شد.",
        "data": contacts_list
    }), 200

@app.route("/api/contacts", methods=["POST"])
def add_contact():

    contact = request.get_json()

    if not contact:
        return jsonify({
            "success": False,
            "message": "اطلاعات مخاطب ارسال نشده است."
        }), 400

    result = contact_service.add_contact(contact)

    if not result["success"]:
        return jsonify(result), 400

    contact_id = result["data"]

    new_contact = contact_service.get_contact(contact_id)

    contact_data = {
        "id": new_contact[0],
        "first_name": new_contact[1],
        "last_name": new_contact[2],
        "phone_number": new_contact[3],
        "alternative_phone": new_contact[4],
        "email": new_contact[5],
        "address": new_contact[6],
        "description": new_contact[7]
    }

    return jsonify({
        "success": True,
        "message": "مخاطب با موفقیت اضافه شد.",
        "data": contact_data
    }), 201

@app.route("/api/contacts/<int:contact_id>", methods=["PUT"])
def update_contact(contact_id):

    contact = request.get_json()

    if not contact:
        return jsonify({
            "success": False,
            "message": "اطلاعات جدید مخاطب ارسال نشده است."
        }), 400

    result = contact_service.update_contact(contact_id, contact)

    if not result["success"]:
        status_code = 404 if "پیدا نشد" in result["message"] else 400
        return jsonify(result), status_code

    updated_contact = contact_service.get_contact(contact_id)

    contact_data = {
        "id": updated_contact[0],
        "first_name": updated_contact[1],
        "last_name": updated_contact[2],
        "phone_number": updated_contact[3],
        "alternative_phone": updated_contact[4],
        "email": updated_contact[5],
        "address": updated_contact[6],
        "description": updated_contact[7]
    }

    return jsonify({
        "success": True,
        "message": "اطلاعات مخاطب با موفقیت ویرایش شد.",
        "data": contact_data
    }), 200

@app.route("/api/contacts/<int:contact_id>", methods=["DELETE"])
def delete_contact(contact_id):

    result = contact_service.delete_contact(contact_id)

    if not result["success"]:
        return jsonify(result), 404

    return jsonify({
        "success": True,
        "message": "مخاطب با موفقیت حذف شد."
    }), 200

@app.route("/")
def home():
    return "Contact API is running!"


if __name__ == "__main__":
    app.run(debug=True)