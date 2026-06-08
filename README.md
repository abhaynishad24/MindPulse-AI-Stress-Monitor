# 🧠 MindPulse: Enterprise AI Stress Analytics Dashboard

MindPulse is an advanced, production-ready AI application designed to monitor human stress levels in real-time by processing facial micro-movements and spatial biometrics. Built using Python, OpenCV, and Streamlit, it offers immediate micro-interventions alongside downstream data logging.

## 🚀 Key Features
*Live Computer Vision Queue:** High-frequency face tracking using Cascade classifiers to compute structural displacement.
*Dynamic AI Stress-Relief Insights:** Live, real-time contextual feedback box that updates with actionable behavioral advice (e.g., breathing cues, posture adjustment) based on the user's stress level.
*Premium Enterprise UI:** Sleek, responsive dark-themed dashboard utilizing a state-cached tabs layout for an industrial product feel.
*Telemetry Data Logging:** Automatically generates a time-sequential (`Chrono Timestamped`) database logs backend during active monitoring sessions.
*Corporate CSV Export:** Instantly parses internal sessions into an interactive table, supporting full telemetry data downloads for analytics.

## 🛠️ Tech Stack
*Language: Python 3.13+
*Framework: Streamlit (Web UI Infrastructure)
*Computer Vision: OpenCV (cv2)
*Data Processing:Pandas, NumPy

## 📦 Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/abhaynishad24/AI-Stress-Detector-Dashboard.git](https://github.com/abhaynishad24/AI-Stress-Detector-Dashboard.git)
   cd AI-Stress-Detector-Dashboard
   
--> Install core dependencies : pip install streamlit opencv-python pandas numpy
--> Run the application : python -m streamlit run app.py

--> Telemetry Log Structure
    The system compiles session data under precise technical headings:
    Chrono Timestamp: Sequential system execution time logging.
    Telemetry Vector: Quantified movement displacement metrics.
    Diagnostic State: Categorized cognitive load boundaries (Normal, Restless, Stressed).
   


   
