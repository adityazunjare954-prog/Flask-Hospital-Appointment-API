from flask import Blueprint, request, jsonify, current_app

from .storage import load_data, save_data
from .validators import validate_appointment


api = Blueprint("api", __name__)


def get_file():
    return current_app.config["APPOINTMENTS_FILE"]


@api.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Hospital Appointment API is running"
    }), 200


@api.route("/appointments", methods=["GET"])
def get_appointments():
    appointments = load_data(get_file())

    return jsonify({
        "status": "success",
        "total": len(appointments),
        "appointments": appointments
    }), 200


@api.route("/appointments/<int:appointment_id>", methods=["GET"])
def get_appointment(appointment_id):
    appointments = load_data(get_file())

    for appointment in appointments:
        if appointment["id"] == appointment_id:
            return jsonify({
                "status": "success",
                "appointment": appointment
            }), 200

    return jsonify({
        "error": "Appointment not found"
    }), 404


@api.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.get_json(silent=True)

    error = validate_appointment(data)

    if error:
        return jsonify({"error": error}), 400

    appointments = load_data(get_file())

    for appointment in appointments:
        if (
            appointment["doctor_name"].casefold()
            == data["doctor_name"].strip().casefold()
            and appointment["date"] == data["date"]
            and appointment["time"] == data["time"]
        ):
            return jsonify({
                "error": "Doctor is already booked at this time"
            }), 409

    new_appointment = {
        "id": max(
            (item["id"] for item in appointments),
            default=0
        ) + 1,
        "patient_name": data["patient_name"].strip(),
        "doctor_name": data["doctor_name"].strip(),
        "date": data["date"],
        "time": data["time"],
        "status": "Booked"
    }

    appointments.append(new_appointment)
    save_data(get_file(), appointments)

    return jsonify({
        "status": "success",
        "message": "Appointment booked successfully",
        "appointment": new_appointment
    }), 201