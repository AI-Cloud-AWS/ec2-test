from flask import Flask, jsonify
from datetime import datetime, timezone
import socket
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return """
    <html>
        <head><title>EC2 HTTP Test</title></head>
        <body style="font-family: Arial; text-align: center; margin-top: 80px;">
            <h1 style="color: green;">EC2 is reachable!</h1>
            <p>HTTP connectivity successful.</p>
            <p>Hostname: {}</p>
            <p>Time: {}</p>
            <p><a href="/health">Health endpoint</a></p>
        </body>
    </html>
    """.format(
        socket.gethostname(),
        datetime.now(timezone.utc).isoformat()
    )

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "OK",
        "message": "EC2 is reachable via HTTP",
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "application": "EC2 HTTP Test",
        "status": "running"
    }), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
