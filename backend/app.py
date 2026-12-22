import os
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(
        status="OK",
        message="EC2 is reachable via HTTP",
        hostname=socket.gethostname(),
        timestamp=datetime.now(timezone.utc).isoformat(),
    )


@app.get("/status")
def status():
    return jsonify(application="EC2 HTTP Test", status="running")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
