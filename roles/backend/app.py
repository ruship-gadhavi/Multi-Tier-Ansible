from flask import Flask, jsonify
import socket

app = flask(__name__)

@app.route("/")
def home():
    return jsonify(
            message="Hello from Backend API",
            hostname=socket.gethostname()
        )
    if __name__ == "__name__":
        app.run(host="0.0.0.0",port=5000)
