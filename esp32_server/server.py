from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

latest_data = {
    "device": "None",
    "voltage": 0,
    "time": ""
}

@app.route('/api/voltage', methods=['POST'])
def receive_voltage():

    global latest_data

    data = request.json

    latest_data["device"] = data['device_id']
    latest_data["voltage"] = data['voltage']
    latest_data["time"] = datetime.now()

    return jsonify({"status": "success"})

@app.route('/')
def dashboard():

    return f"""
    <h1>ESP32 Voltage Monitor</h1>
    <h2>Device : {latest_data['device']}</h2>
    <h2>Voltage : {latest_data['voltage']} V</h2>
    <h2>Time : {latest_data['time']}</h2>
    """

if __name__ == '__main__':
    app.run()