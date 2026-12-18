import pytest
from datetime import date, timedelta

from hospital_api import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "APPOINTMENTS_FILE": str(
            tmp_path / "appointments.json"
        )
    })

    with app.test_client() as client:
        yield client


def valid_payload():
    future_date = (
        date.today() + timedelta(days=1)
    ).isoformat()

    return {
        "patient_name": "Aditya",
        "doctor_name": "Pooja",
        "date": future_date,
        "time": "12:00"
    }


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "success"


def test_get_empty_appointments(client):
    response = client.get("/appointments")

    assert response.status_code == 200
    assert response.json["total"] == 0


def test_create_appointment(client):
    response = client.post(
        "/appointments",
        json=valid_payload()
    )

    assert response.status_code == 201
    assert response.json["appointment"]["patient_name"] == "Aditya"


def test_get_appointments(client):
    client.post("/appointments", json=valid_payload())

    response = client.get("/appointments")

    assert response.status_code == 200
    assert response.json["total"] == 1


def test_get_single_appointment(client):
    client.post("/appointments", json=valid_payload())

    response = client.get("/appointments/1")

    assert response.status_code == 200
    assert response.json["appointment"]["id"] == 1


def test_missing_appointment(client):
    response = client.get("/appointments/999")

    assert response.status_code == 404


def test_missing_fields(client):
    response = client.post(
        "/appointments",
        json={"patient_name": "Aditya"}
    )

    assert response.status_code == 400


def test_invalid_json(client):
    response = client.post(
        "/appointments",
        data="invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400


def test_past_date(client):
    payload = valid_payload()
    payload["date"] = (
        date.today() - timedelta(days=1)
    ).isoformat()

    response = client.post("/appointments", json=payload)

    assert response.status_code == 400


def test_duplicate_booking(client):
    payload = valid_payload()

    first = client.post("/appointments", json=payload)
    second = client.post("/appointments", json=payload)

    assert first.status_code == 201
    assert second.status_code == 409


def test_response_timing(client):
    response = client.get("/health")

    assert "X-Response-Time-ms" in response.headers


def test_invalid_time(client):
    payload = valid_payload()
    payload["time"] = "25:90"

    response = client.post("/appointments", json=payload)

    assert response.status_code == 400