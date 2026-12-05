
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Secure DevSecOps Application"
    }), 200


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevSecOps App"
    }), 200


if __name__ == "__main__":
    # Justification: 0.0.0.0 is required inside Docker to accept external connections.
    # Exposure is controlled by the Docker port mapping.
    app.run(host="0.0.0.0", port=5000)  # nosemgrep: python.flask.security.audit.app-run-param-config.avoid_app_run_with_bad_host



