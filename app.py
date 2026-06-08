import streamlit as st
import cv2
import numpy as np
import time
import math
import pandas as pd
import random

# Page Configuration - Set to Wide mode by default
st.set_page_config(
    page_title="MindPulse | Enterprise AI Stress Analytics", 
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- [FIXED] CUSTOM CSS INJECTION FOR PREMIUM LOOK ---
st.markdown("""
    <style>
        /* Main background and font styling */
        .main { background-color: #0e1117; color: #ffffff; }
        .stTabs [data-baseweb="tab-list"] { gap: 24px; }
        .stTabs [data-baseweb="tab"] {
            font-size: 18px;
            font-weight: 600;
            color: #a3a8b4;
            padding: 10px 20px;
            border-radius: 4px;
        }
        .stTabs [data-baseweb="tab"]:hover { color: #00ffa2; }
        .stTabs [aria-selected="true"] { color: #00ffa2 !important; border-bottom-color: #00ffa2 !important; }
        
        /* Metric Box Border styling */
        div[data-testid="stMetricValue"] { font-size: 32px; font-weight: bold; color: #00ffa2; }
        div[data-testid="stMetricLabel"] { color: #a3a8b4; font-size: 14px; text-transform: uppercase; letter-spacing: 1px; }
        
        /* Custom card styling */
        .insight-card {
            background-color: #161b22;
            padding: 20px;
            border-radius: 8px;
            border-left: 5px solid #00ffa2;
            margin-top: 15px;
        }
    </style>
""", unsafe_allow_html=True) # <-- Yeh part humne sahi kar diya hai

# App Header Banner
st.title("🧠 MindPulse: Enterprise AI Stress Analytics Dashboard")
st.markdown("`Protocol Version: 4.2 (Production-Ready)` &nbsp;|&nbsp; `AI Model: Cascade Biometrics Pipeline`")
st.markdown("---")

# Sidebar Controls
st.sidebar.header("⚙️ Core Controls")
run_app = st.sidebar.checkbox("🚀 Activate AI Engine", value=False)

# Dynamic Reset Interactivity Feature
if st.sidebar.button("🔄 Reset Telemetry Logs"):
    st.session_state.stress_history = [0] * 30
    st.session_state.report_data = []
    st.sidebar.success("Telemetry arrays cleared!")
    time.sleep(0.5)
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("""
**💡 Dashboard Capabilities:**
- **Tab 1 (Live Feed):** Real-time computer vision queue with responsive dynamic tip injection.
- **Tab 2 (Analytics):** Post-session telemetry visualization, custom KPIs, and corporate CSV export options.
""")

# --- HIGH INTERACTIVITY TABS ---
tab1, tab2 = st.tabs(["📹 Live Detection Hub", "📊 Post-Session Analytics & Logs"])

# AI Stress Relief Pools
calm_tips = [
    "✨ Posture Composure: Perfect setup. Your facial biometrics reflect a stable focus state.",
    "🧘‍♂️ Respiratory Sync: Your micro-movements are minimal. Maintain steady breathing.",
    "👍 Optimal Zone: Cognitive load appears balanced. Continue your current workflow state."
]
stress_tips = [
    "⚠️ Micro-Intervention: Drop your shoulders immediately and take a deep 4-second breath.",
    "⚠️ Tension Spike: Facial displacement is high. Consciously loosen your jaw muscles.",
    "⚠️ Posture Drift: Lean back from the monitor screen and realign your eye line level.",
    "⚠️ Vision Reset: Look away from the display panel toward an object 20 feet away for 10 seconds."
]

# Initialize Session States
if 'stress_history' not in st.session_state:
    st.session_state.stress_history = [0] * 30
if 'report_data' not in st.session_state:
    st.session_state.report_data = []

# Load Model File
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Global variables
last_x, last_y = 0, 0
movement_score = 0
start_time = time.time()
stress_status = "Awaiting Activation"
status_short = "Normal"
current_tip = "Activate the AI Engine from the sidebar to begin tracking metrics."

# --- TAB 1: LIVE HUB ---
with tab1:
    col1, col2 = st.columns([5, 4])
    
    with col1:
        st.markdown("### 🖥️ High-Frequency Processing Frame")
        frame_placeholder = st.empty()
        
        # Professional Notification Box for Tips
        st.markdown("### ⚡ Live Micro-Interventions")
        tip_placeholder = st.empty()
        tip_placeholder.info(current_tip)

    with col2:
        st.markdown("### 📉 Real-Time Waveform Stream")
        chart_placeholder = st.empty()
        chart_placeholder.line_chart(st.session_state.stress_history)

# --- LIVE ENGINE PROCESSING ---
if run_app:
    cap = cv2.VideoCapture(0)
    
    while cap.isOpened() and run_app:
        success, frame = cap.read()
        if not success:
            st.error("Hardware Device Failure: Unable to bind webcam channel.")
            break
            
        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
        
        if len(faces) > 0:
            for (x, y, w, h) in faces:
                # Custom Cyan color box for a high-tech feel
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 162), 2)
                
                if last_x != 0 and last_y != 0:
                    movement = math.sqrt((x - last_x)**2 + (y - last_y)**2)
                    if movement > 2:
                        movement_score += movement
                last_x, last_y = x, y
        
        # Interval check: 1 Second processing step
        current_time = time.time()
        if current_time - start_time > 1:
            score = min(int(movement_score), 150)
            st.session_state.stress_history.pop(0)
            st.session_state.stress_history.append(score)
            
            # Classification thresholds
            if movement_score > 100:
                stress_status = "🔴 SYSTEM CRITICAL: HIGH STRESS"
                status_short = "Stressed"
                current_tip = random.choice(stress_tips)
                with tab1: tip_placeholder.error(current_tip)
            elif movement_score > 35:
                stress_status = "🟡 ELEVATED ADAPTATION: RESTLESS"
                status_short = "Restless"
                current_tip = random.choice(stress_tips)
                with tab1: tip_placeholder.warning(current_tip)
            else:
                stress_status = "🟢 SYSTEM NOMINAL: CALM"
                status_short = "Normal"
                current_tip = random.choice(calm_tips)
                with tab1: tip_placeholder.success(current_tip)
            
            # Append log files to telemetry storage
            timestamp = time.strftime('%H:%M:%S', time.localtime(current_time))
            st.session_state.report_data.append({
                "Chrono Timestamp": timestamp,
                "Telemetry Vector": score,
                "Diagnostic State": status_short
            })
                
            movement_score = 0
            start_time = current_time
            
        # UI Renders inside Tab 1
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        cv2.putText(frame_rgb, f"AI Status: {stress_status}", (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 162), 2, cv2.LINE_AA)
        
        with tab1:
            frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)
            chart_placeholder.line_chart(st.session_state.stress_history)
            
        time.sleep(0.01)
        
    cap.release()

# --- TAB 2: POST-SESSION ANALYTICS & LOGS ---
with tab2:
    if len(st.session_state.report_data) > 0:
        df = pd.DataFrame(st.session_state.report_data)
        
        # High-End Metric Banner
        st.markdown("### 📊 Consolidated Session Summary")
        kpi1, kpi2, kpi3 = st.columns(3)
        
        active_scores = [v for v in st.session_state.stress_history if v > 0]
        avg_score = int(np.mean(active_scores)) if active_scores else 0
        peak_score = int(np.max(st.session_state.stress_history))
        stressed_cycles = len(df[df["Diagnostic State"] == "Stressed"])
        stress_index_percentage = int((stressed_cycles / len(df)) * 100) if len(df) > 0 else 0
        
        kpi1.metric(label="📊 Running Vector Average", value=f"{avg_score} PTS")
        kpi2.metric(label="🔥 Session Peak Vector", value=f"{peak_score} PTS")
        kpi3.metric(label="🎯 Cumulative Stress Index", value=f"{stress_index_percentage}%")
        
        st.markdown("---")
        
        rep_col1, rep_col2 = st.columns([1, 2])
        
        with rep_col1:
            st.markdown("### 📥 Secure Data Export")
            st.write("Extract the current session logs into a standard structured format for historical tracking.")
            
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Export Full Telemetry Report (.CSV)",
                data=csv,
                file_name="MindPulse_Telemetry_Log.csv",
                mime="text/csv",
                use_container_width=True
            )
            
        with rep_col2:
            st.markdown("### 📄 Real-time Database Log Stream")
            st.dataframe(df, use_container_width=True)
            
    else:
        st.info("No active logs detected. Toggle 'Activate AI Engine' and allow the system to collect telemetry points.")