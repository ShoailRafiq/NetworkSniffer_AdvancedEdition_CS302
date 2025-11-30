from flask import Flask, jsonify
from sniffer.capture_stub import simulate_packet_capture

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "API running"})

@app.route("/start_capture")
def start_capture():
    simulate_packet_capture()
    return jsonify({"status": "capture started", "logged_packets": 5})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(debug=True)
