from datetime import datetime, date


def validate_appointment(data):
    if not isinstance(data, dict):
        return "Request must contain a JSON object"

    required = [
        "patient_name",
        "doctor_name",
        "date",
        "time"
    ]

    for field in required:
        if field not in data:
            return f"Missing required field: {field}"

        if not isinstance(data[field], str) or not data[field].strip():
            return f"{field} must be a non-empty string"

    try:
        appointment_date = datetime.strptime(
            data["date"], "%Y-%m-%d"
        ).date()

        if appointment_date.isoformat() != data["date"]:
            return "Date must use YYYY-MM-DD format"

        datetime.strptime(data["time"], "%H:%M")

    except ValueError:
        return "Invalid date or time format"

    if appointment_date < date.today():
        return "Cannot book appointments in the past"

    return None