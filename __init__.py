import time
from flask import Flask, jsonify, g

from .routes import api


def create_app(test_config=None):
    app = Flask(__name__)

    app.config["APPOINTMENTS_FILE"] = "instance/appointments.json"

    if test_config:
        app.config.update(test_config)

    app.register_blueprint(api)

    @app.before_request
    def start_timer():
        g.start_time = time.perf_counter()

    @app.after_request
    def response_timer(response):
        elapsed = (time.perf_counter() - g.start_time) * 1000
        response.headers["X-Response-Time-ms"] = f"{elapsed:.2f}"
        return response

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({"error": "Internal server error"}), 500

    return app