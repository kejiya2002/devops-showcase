from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Hello from the DevOps Showcase API!",
        "status": "running"
    })


@app.route("/health")
def health():
    """Health check endpoint - used by uptime monitors and load balancers."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/version")
def version():
    return jsonify({"version": "1.0.0"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
