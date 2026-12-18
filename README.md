# Flask Hospital Appointment Booking API

## Description
A RESTful Hospital Appointment Booking API developed
using Python and Flask.

## Features
- GET all appointments
- GET appointment by ID
- POST new appointments
- JSON request and response handling
- Input validation
- Duplicate booking prevention
- Error handling
- JSON data persistence
- API response timing
- Automated testing

## Technologies
- Python
- Flask
- REST API
- JSON
- Pytest
- GitHub Actions

## Installation

pip install -r requirements.txt

## Run Application

python run.py

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check API status |
| GET | /appointments | View appointments |
| GET | /appointments/1 | View appointment by ID |
| POST | /appointments | Book appointment |

## POST JSON Example

{
  "patient_name": "Aditya",
  "doctor_name": "Pooja",
  "date": "2026-12-19",
  "time": "12:00"
}

## Run Tests

python -m pytest -v

## Error Handling
- 400 Bad Request
- 404 Not Found
- 409 Conflict
- 500 Internal Server Error

## Project Level
Intermediate - Level 10