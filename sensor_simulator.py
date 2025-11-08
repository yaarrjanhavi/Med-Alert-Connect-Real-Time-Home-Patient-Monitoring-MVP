# sensor_simulator.py
import requests
import time
import random
import json

# --- CONFIGURATION ---
API_URL = "http://127.0.0.1:5000/api/vitals"
PATIENT_ID = "P-7042"
NORMAL_HR_RANGE = (60, 100)
CRITICAL_HR_RANGE_LOW = (40, 50)
CRITICAL_HR_RANGE_HIGH = (110, 130)

def generate_heart_rate():
    """Generates a Heart Rate, sometimes spiking to an alert level."""
    # 80% chance of being normal
    if random.random() < 0.80:
        hr = random.randint(*NORMAL_HR_RANGE)
    # 20% chance of being an alert (low or high)
    else:
        if random.random() < 0.5:
            # Low alert
            hr = random.randint(*CRITICAL_HR_RANGE_LOW)
        else:
            # High alert
            hr = random.randint(*CRITICAL_HR_RANGE_HIGH)
    return hr

def send_data(hr):
    """Packages and sends the data to the Flask API."""
    is_alert = not (NORMAL_HR_RANGE[0] <= hr <= NORMAL_HR_RANGE[1])

    data_payload = {
        "patient_id": PATIENT_ID,
        "heart_rate": hr,
        "is_alert": is_alert,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    try:
        response = requests.post(API_URL, json=data_payload)
        response.raise_for_status() # Raise an exception for bad status codes
        print(f"[{data_payload['timestamp']}] Data Sent: HR={hr}, Alert={is_alert}. Response: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to Flask API at {API_URL}. Is it running?")
    except requests.exceptions.HTTPError as e:
        print(f"Error sending data: {e}")

if __name__ == "__main__":
    print(f"--- Starting Sensor Simulator for Patient {PATIENT_ID} ---")
    while True:
        hr = generate_heart_rate()
        send_data(hr)
        # Send data every 5 seconds
        time.sleep(5)