# app.py
from flask import Flask, request, jsonify, render_template
import time

app = Flask(__name__)

# Simple in-memory storage for the latest vital sign data and all alerts
LATEST_VITALS = {}
ALERT_LOG = []
PATIENT_NAME = "Alice Smith (P-7042)"

@app.route('/api/vitals', methods=['POST'])
def receive_vitals():
    """API endpoint to receive patient data from the sensor simulator."""
    data = request.get_json()
    
    # 1. Input Validation (Essential for robustness)
    required_keys = ["patient_id", "heart_rate", "is_alert", "timestamp"]
    if not all(k in data for k in required_keys):
        return jsonify({"message": "Missing required data keys"}), 400

    patient_id = data['patient_id']
    hr = data['heart_rate']
    is_alert = data['is_alert']
    
    # 2. Store Latest Data
    LATEST_VITALS[patient_id] = {
        "heart_rate": hr,
        "is_alert": is_alert,
        "timestamp": data['timestamp'],
        "patient_name": PATIENT_NAME
    }
    
    # 3. Alert Logic (CRITICAL: Log it)
    if is_alert:
        alert_entry = {
            "time": data['timestamp'],
            "patient": PATIENT_NAME,
            "hr": hr,
            "message": f"CRITICAL: Heart Rate is {hr} BPM!"
        }
        ALERT_LOG.insert(0, alert_entry) # Add to the start of the list
        print(f"!!! ALERT !!!: {alert_entry['message']}")

    return jsonify({"message": "Data received successfully"}), 200

@app.route('/api/latest', methods=['GET'])
def get_latest_vitals():
    """API endpoint for the dashboard to fetch the latest data."""
    # For this MVP, we just return the latest data for our one simulated patient
    patient_id = "P-7042"
    latest = LATEST_VITALS.get(patient_id, {
        "heart_rate": "N/A", "is_alert": False, "timestamp": "N/A", "patient_name": PATIENT_NAME
    })
    
    return jsonify({
        "vitals": latest,
        "alerts": ALERT_LOG[:5] # Return only the 5 most recent alerts
    })

@app.route('/')
def dashboard():
    """Serves the main caregiver dashboard page."""
    return render_template('dashboard.html')

if __name__ == '__main__':
    print("--- Starting Flask Backend (Caregiver Dashboard) ---")
    # Setting debug=True allows for autoreload, but for this hackathon
    # we'll keep it simple. Run this first, then the simulator.
    app.run(debug=False)