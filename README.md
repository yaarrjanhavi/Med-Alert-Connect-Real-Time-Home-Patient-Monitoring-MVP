
## 💡 Med-Alert Connect: Real-Time Home Patient Monitoring MVP

A scalable **HealthTech** solution demonstrating proactive, life-saving alert systems for at-risk patients living alone.

### 🎯 Problem Solved

The lack of continuous, real-time monitoring for elderly or chronic patients living at home leads to delayed interventions during critical events (e.g., heart rate spikes or crashes). This MVP provides instant, centralized alerting to caregivers.

-----

### ⚙️ Technical Stack

| Component | Technology Used | Purpose |
| :--- | :--- | :--- |
| **Backend/API** | **Python (Flask)** | Handles data processing, alert logic, and serves the dashboard. |
| **Data Ingestion** | **RESTful API (`POST` requests)** | Simulates secure data transmission from an IoT/wearable device. |
| **Frontend** | **HTML/CSS/JavaScript** | Dynamic, auto-refreshing caregiver dashboard. |
| **Dependencies** | `requests`, `Flask` | Libraries for API calls and server management. |

-----

### 🚀 Setup & Execution Guide

Follow these steps to run the Med-Alert Connect MVP locally.

#### Prerequisites

  * Python 3.x installed.
  * The project folder (`med-alert-connect/`) containing: `app.py`, `sensor_simulator.py`, and the `templates/` directory with `dashboard.html` inside.

#### 1\. Install Dependencies

First, ensure you have the required libraries.

```bash
pip install -r requirements.txt
# Alternatively, if you didn't create requirements.txt:
# pip install Flask requests
```

#### 2\. Start the Backend Server (Terminal 1)

Open your **first terminal** and start the Flask application. This will host the API and the dashboard.

```bash
python app.py
```

*(The server will run at `http://127.0.0.1:5000`)*

#### 3\. Start the Sensor Simulator (Terminal 2)

Open a **second terminal** and run the simulator script. This script sends a new heart rate reading every 5 seconds, occasionally triggering a critical alert.

```bash
python sensor_simulator.py
```

#### 4\. View the Dashboard

Open your web browser and navigate to the following URL to see the live data feed:

```
http://127.0.0.1:5000
```

-----

### 🔮 Future Enhancements (Roadmap)

To elevate this MVP to a production-ready system, the following features are planned:

  * **Data Persistence:** Implement a **SQLite** or **PostgreSQL** database to save all historical vital sign data.
  * **Data Visualization:** Integrate **Chart.js** to display a 24-hour trend line of the patient's heart rate, offering better diagnostic context.
  * **External Alerting:** Integrate **Twilio** to send immediate SMS messages or email notifications when a critical alert is triggered.
  * **Multi-Patient Support:** Refactor the dashboard to allow caregivers to monitor a list of patients instead of just one.
