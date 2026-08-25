# 🌾 RiceTwin AI — Backend

### FastAPI Backend for an AI-Enabled Digital Twin Framework for Intelligent Rice Farming

RiceTwin AI Backend is the central backend service of the RiceTwin intelligent rice farming platform.

It connects the IoT field system, AI disease detection module, Digital Twin, database, and Flutter mobile application into a unified system.

The backend is responsible for receiving sensor data, processing rice leaf images, running AI disease prediction, storing historical information, calculating environmental risk, synchronizing Digital Twin data, and controlling the relay-connected water pump.

---

## 🌱 About RiceTwin AI

RiceTwin AI is an AI-enabled Digital Twin framework developed for intelligent rice farming.

The complete system integrates:

- 🌡️ Environmental IoT sensors
- 📷 ESP32-CAM
- 📡 MQTT communication
- ⚡ FastAPI backend
- 🧠 EfficientNetV2B3 disease classification
- 🗄️ SQLite database
- 🌐 REST APIs
- 🌾 Digital Twin
- 📱 Flutter mobile application
- 💧 Relay-controlled water pump

The backend acts as the central communication and processing layer between these components.

---

# 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │    Rice Field       │
                    │                     │
                    │ Temperature         │
                    │ Humidity            │
                    │ Soil Moisture       │
                    │ Soil pH             │
                    │ Light Intensity     │
                    └──────────┬──────────┘
                               │
                               │ MQTT
                               ▼
                    ┌─────────────────────┐
                    │      FastAPI        │
                    │      Backend        │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        ┌───────────┐    ┌────────────┐   ┌─────────────┐
        │  SQLite   │    │ Efficient- │   │ Environmental│
        │ Database  │    │ NetV2B3    │   │ Risk Engine │
        └───────────┘    └────────────┘   └─────────────┘
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    ┌─────────────────────┐
                    │    Digital Twin     │
                    └──────────┬──────────┘
                               │
                               │ REST API
                               ▼
                    ┌─────────────────────┐
                    │ Flutter Mobile App  │
                    └──────────┬──────────┘
                               │
                               │ Control Command
                               ▼
                    ┌─────────────────────┐
                    │ Relay + Water Pump  │
                    └─────────────────────┘
```

---

# ⚙️ Main Responsibilities

The backend provides the following functions:

### 1. IoT Data Reception

Receives environmental readings from the ESP32 through MQTT.

The system monitors:

- Temperature
- Humidity
- Soil moisture
- Soil pH
- Light intensity

### 2. Image Processing

Receives rice leaf images captured by the ESP32-CAM through REST API requests.

### 3. AI Disease Prediction

Processes rice leaf images using the trained EfficientNetV2B3 model.

The model supports seven classes:

```text
Healthy
Insect
Leaf Scald
Rice Blast
Rice Leaffolder
Rice Stripes
Rice Tungro
```

### 4. Environmental Risk Analysis

The backend analyzes environmental sensor values to determine the current field risk condition.

### 5. Digital Twin Synchronization

The latest sensor readings, disease prediction, environmental risk, and pump status are synchronized with the Digital Twin.

### 6. Database Management

SQLite is used to store:

- Sensor readings
- Disease predictions
- Confidence values
- Environmental risk
- Historical records
- Pump status

### 7. Pump Control

The backend receives pump-control requests from the Flutter application and communicates the command to the ESP32/relay system.

---

# 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend Framework | FastAPI |
| Programming Language | Python |
| AI Framework | TensorFlow |
| AI Model | EfficientNetV2B3 |
| Database | SQLite |
| IoT Communication | MQTT |
| API Communication | REST API |
| Mobile Client | Flutter |
| Microcontroller | ESP32 |
| Camera | ESP32-CAM |
| Actuator | Relay-controlled Water Pump |

---

# 📁 Recommended Project Structure

```text
ricetwin_ai-backend/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   └── ...
│
├── model/
│   └── EfficientNetV2B3 model
│
├── database/
│   └── ...
│
├── uploads/
│   └── ...
│
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── LICENSE
```

> The exact folder structure may differ depending on the current implementation.

---

# 💻 Requirements

Before starting the backend, install:

- Python 3.10 or newer
- pip
- Git
- MQTT broker
- TensorFlow-compatible environment

Recommended:

```text
Python >= 3.10
```

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/akhtarujjaman007/Digital-twin-Rice-field-ricetwin_ai-backend.git
```

Enter the project directory:

```bash
cd Digital-twin-Rice-field-ricetwin_ai-backend
```

---

# 🐍 2. Create a Virtual Environment

### Windows

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, your terminal should show something similar to:

```text
(venv)
```

---

# 📦 3. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔐 4. Environment Configuration

Create a `.env` file in the backend root directory.

Example:

```env
MQTT_BROKER=localhost
MQTT_PORT=1883

DATABASE_URL=sqlite:///./ricetwin.db

MODEL_PATH=./model/model.keras

HOST=0.0.0.0
PORT=8000
```

> Use the variable names required by your actual backend implementation. Do not upload private credentials or secrets to GitHub.

---

# 📡 5. MQTT Setup

RiceTwin uses MQTT for environmental sensor communication.

The ESP32 publishes sensor readings to the configured MQTT broker.

Example data:

```json
{
  "temperature": 29.0,
  "humidity": 62.0,
  "soil_moisture": 66.2,
  "soil_ph": 6.8,
  "light_intensity": 72
}
```

The FastAPI backend subscribes to the configured MQTT topic and processes the incoming data.

Example:

```text
ESP32
  │
  │ MQTT
  ▼
MQTT Broker
  │
  ▼
FastAPI Backend
```

---

# ▶️ 6. Start the FastAPI Backend

Depending on your project entry point, run:

```bash
uvicorn app.main:app --reload
```

or:

```bash
uvicorn main:app --reload
```

The backend should become available at:

```text
http://127.0.0.1:8000
```

---

# 📚 7. FastAPI API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

Open:

```text
http://127.0.0.1:8000/docs
```

### ReDoc

Open:

```text
http://127.0.0.1:8000/redoc
```

These interfaces allow developers to test available API endpoints directly from the browser.

---

# 🔌 8. REST API Communication

The Flutter application communicates with the backend using REST APIs.

The application can retrieve information such as:

- Current sensor values
- Historical sensor data
- Disease predictions
- Prediction confidence
- Environmental risk
- Digital Twin state
- Pump status

The ESP32-CAM uploads rice leaf images through the backend API for AI analysis.

---

# 🧠 9. AI Disease Detection

The backend uses the trained:

```text
EfficientNetV2B3
```

model for rice leaf disease classification.

### Processing Pipeline

```text
ESP32-CAM
     │
     ▼
Rice Leaf Image
     │
     ▼
Image Preprocessing
     │
     ├── Resize
     ├── RGB Conversion
     └── Normalization
     │
     ▼
EfficientNetV2B3
     │
     ▼
Disease Prediction
     │
     ▼
Confidence Score
     │
     ▼
SQLite + Digital Twin + Flutter
```

The implemented research system evaluates seven rice-related classes.

---

# 🌾 10. Digital Twin

The backend maintains the data required to synchronize the Digital Twin with the physical rice field.

The Digital Twin can reflect:

- Environmental conditions
- Disease status
- Environmental risk
- Historical information
- Pump status
- Latest ESP32-CAM diagnosis

The synchronization flow is:

```text
Physical Rice Field
        │
        ▼
      ESP32
        │
        ▼
     Backend
        │
        ▼
   Data Processing
        │
        ▼
   Digital Twin
        │
        ▼
 Flutter Application
```

---

# 💧 11. Water Pump Control

The system includes a relay-controlled water pump.

The Flutter application can send a pump control request through the FastAPI backend.

```text
Flutter App
     │
     │ REST API
     ▼
FastAPI Backend
     │
     ▼
ESP32
     │
     ▼
Relay
     │
     ▼
Water Pump
```

The current pump state is also synchronized with the Digital Twin.

---

# 🧪 12. Testing Without Physical Hardware

## Important

The **physical hardware system has been built and implemented** as part of the RiceTwin project.

The hardware includes:

- ESP32
- ESP32-CAM
- Environmental sensors
- Relay module
- Water pump
- Power supply

However, **the software repository is also designed to support testing and demonstration using simulated data**.

This allows developers and researchers to test the backend without continuously connecting the physical hardware.

### Simulation Mode

During software testing:

```text
Simulated Sensor Data
        │
        ▼
MQTT / API
        │
        ▼
FastAPI Backend
        │
        ├── SQLite
        ├── AI Model
        ├── Risk Analysis
        └── Digital Twin
        │
        ▼
Flutter Application
```

Simulation can be used to test:

- Sensor monitoring
- Backend communication
- Database storage
- AI prediction
- Risk calculation
- Digital Twin synchronization
- Flutter visualization
- Pump-control logic

---

# 🔧 13. Real Hardware Deployment

For real agricultural deployment, the simulation layer can be replaced or connected to the actual hardware.

The developer can configure:

```text
ESP32
   │
   ├── Temperature Sensor
   ├── Humidity Sensor
   ├── Soil Moisture Sensor
   ├── Soil pH Sensor
   └── Light Sensor
```

and:

```text
ESP32-CAM
      │
      ▼
Rice Leaf Image
```

The relay and pump can then be connected to the ESP32 according to the actual hardware configuration.

**Hardware modification should be performed according to the specific sensors, voltage requirements, GPIO configuration, and deployment environment.**

---

# 🧪 14. Backend Testing

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

Use the Swagger interface to test the available endpoints.

For example:

```text
GET  → sensor data
GET  → historical data
POST → image prediction
GET  → disease results
GET  → Digital Twin data
GET  → pump status
POST → pump control
```

> The exact endpoints depend on the current backend implementation.

---

# 📊 15. AI Model Performance

The research prototype achieved the following overall classification performance:

| Metric | Value |
|---|---:|
| Accuracy | 87.93% |
| Precision | 87.42% |
| Recall | 84.08% |
| F1-Score | 85.18% |

These values are reported for the implemented EfficientNetV2B3 rice disease classification module. 

---

# 📱 16. Flutter Application

This backend is designed to work with the RiceTwin Flutter application.

The mobile application provides:

- Dashboard
- Real-time field monitoring
- Digital Twin visualization
- AI disease detection
- Environmental risk
- Historical analytics
- Intelligent recommendations
- Pump control

The Flutter application communicates with this backend through REST APIs.

---

# 🔄 Complete System Workflow

```text
Environmental Sensors
        │
        ▼
      ESP32
        │
        │ MQTT
        ▼
   MQTT Broker
        │
        ▼
 FastAPI Backend
        │
        ├───────────────┐
        │               │
        ▼               ▼
   SQLite DB       AI Model
        │               │
        │               ▼
        │       Disease Prediction
        │               │
        └───────┬───────┘
                ▼
        Environmental Risk
                │
                ▼
          Digital Twin
                │
                ▼
        Flutter Application
                │
          ┌─────┴─────┐
          ▼           ▼
      Monitoring   Pump Control
                      │
                      ▼
                    Relay
                      │
                      ▼
                  Water Pump
```

---

# 🔒 Security

Do not commit sensitive information to GitHub.

Never upload:

```text
.env
API keys
Passwords
Private credentials
Production database credentials
Private certificates
```

Use environment variables for sensitive configuration.

---

# ⚠️ Project Status

### Hardware

**Built and implemented.**

The physical RiceTwin hardware prototype includes the ESP32, ESP32-CAM, environmental sensors, relay, and water pump.

### Software

**Functional prototype / research implementation.**

The backend can be tested using simulated data when the physical hardware is unavailable.

### Production Deployment

The system has been developed primarily as an academic/research prototype. Additional testing, security hardening, hardware calibration, and field validation are recommended before production-scale agricultural deployment.

---

# 📌 Important Disclaimer

This project is an academic research and demonstration project.

The simulation mode is provided to facilitate software testing when the physical hardware is not connected.

For real agricultural deployment, users must configure the hardware, sensors, MQTT broker, network, API settings, and safety mechanisms according to their own environment.

The author does not guarantee that the provided configuration will be suitable for every hardware setup or agricultural environment.

---

# 📜 License & Usage Restrictions

**Copyright © 2026 Sujon Siddiquee. All Rights Reserved.**

This repository is provided publicly for **academic viewing, research reference, and educational purposes**.

No permission is granted to:

- Copy the complete project
- Modify the source code
- Redistribute the project
- Publish derivative versions
- Use the project commercially
- Use the project for money-making activities
- Repackage the project as another product
- Claim the project or substantial portions of it as original work

**Any use, modification, redistribution, publication, or commercial application beyond academic viewing requires prior written permission from the author.**

This project is **not intended or licensed for money-making or commercial purposes**.

For permission requests, contact the author before using or modifying the project.

---

# 👨‍💻 Author

### Md. Akhtarujjaman Siddiquee

IoT & Robotics Engineering  
University of Frontier Technology Bangladesh

GitHub:

https://github.com/akhtarujjaman007

---

# 🔗 Related Project

RiceTwin is composed of multiple components, including the backend and Flutter mobile application.

The backend repository:

**Digital-twin-Rice-field-ricetwin_ai-backend**

---

# 📚 Research

This backend is part of the research project:

> **AI-Enabled Digital Twin Framework for Intelligent Rice Farming Using IoT and Deep Learning**

The research framework integrates IoT sensing, AI-based rice disease diagnosis, Digital Twin synchronization, environmental risk analysis, mobile visualization, and remote water pump control.

---

# ⭐ Acknowledgment

This project was developed as an academic research project focusing on the application of IoT, Artificial Intelligence, Digital Twin technology, and mobile computing for precision rice farming.

---

## 🌾 RiceTwin AI

**Sense → Analyze → Predict → Synchronize → Decide**

## 🌾 RiceTwin AI flutter UI Link :
Link: https://github.com/akhtarujjaman007/Digital-twin-Rice-field-ricetwin_ai-