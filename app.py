import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Smart Borewell Rig Monitor",
    page_icon="⛏️",
    layout="centered",          # mobile style
    initial_sidebar_state="collapsed",
)

# ==================== LANGUAGE PACK (same as you pasted) ====================
LANG_PACK = {
    "en": {
        "app_title": "Smart Borewell Rig Monitoring System",
        "app_sub": "IoT Simulation | AI-based Failure Prediction | Multi-language UI",
        "rig_name": "Rig Name",
        "rig_value": "BW-2024-RIG-01",
        "current_depth": "Current Depth",
        "machine_status": "Machine Status",
        "status_normal": "🟢 NORMAL",
        "status_warning": "🟡 WARNING",
        "status_critical": "🔴 CRITICAL",
        "btn_generate": "Generate Sensor Data",
        "section_realtime": "Real-Time Sensor Readings",
        "sensor_vibration": "Vibration",
        "sensor_pressure": "Hydraulic Pressure",
        "sensor_fuel": "Fuel Level",
        "sensor_depth": "Drilling Depth",
        "unit_percent": "%",
        "unit_bar": "bar",
        "unit_meter": "m",
        "label_critical": "⚠️ CRITICAL",
        "label_warning": "⚠️ WARNING",
        "label_normal": "✓ NORMAL",
        "label_high": "⚠️ HIGH",
        "label_low": "⚠️ LOW",
        "label_progressing": "↓ Progressing",
        "section_health": "Machine Health Score",
        "health_excellent": "EXCELLENT",
        "health_good": "GOOD",
        "health_fair": "FAIR",
        "health_critical": "CRITICAL",
        "health_info_title": "Health Score Interpretation:",
        "health_info_lines": [
            "90-100: Excellent - All systems nominal",
            "70-89 : Good - Minor issues detected",
            "50-69 : Fair - Multiple warnings, attention needed",
            "Below 50: Critical - Immediate action required"
        ],
        "health_current_status": "Current Status:",
        "all_ok": "All systems operating within normal parameters",
        "section_ai_alerts": "AI Monitoring Alerts",
        "no_alerts": "No alerts detected. System operating normally.",
        "section_trends": "Sensor Trends & Analytics",
        "tip_generate": "Generate sensor data to see trend charts. Click 'Generate Sensor Data' button above.",
        "section_history": "Detailed Sensor History",
        "no_history": "No sensor data recorded yet. Click 'Generate Sensor Data' to start monitoring.",
        "footer_line1": "Smart Borewell Rig Monitoring System (Simulation Mode)",
        "footer_line2": "This dashboard uses simulated IoT sensor data and rule-based AI alerts. In production, it connects to ESP32 and real field sensors.",
        "footer_line3": "Designed for professional rig monitoring and predictive maintenance.",
        "alert_vib_gearbox_critical": "HIGH VIBRATION – Possible Gearbox Bearing Failure",
        "alert_vib_gearbox_details": "Vibration is extremely high. Likely damage: gearbox bearings / drill bit imbalance. Reduce RPM and inspect drive train.",
        "alert_vib_bit_warning": "ELEVATED VIBRATION – Drill Bit Wear / Loose Joints",
        "alert_vib_bit_details": "Abnormal vibration detected. Possible worn drill bit or loose drill rod connections. Tighten joints and inspect bit.",
        "alert_pressure_pump_critical": "HIGH HYDRAULIC PRESSURE – Pump Overload / Valve Blockage",
        "alert_pressure_pump_details": "Pressure near danger zone. Possible issues: clogged return line, stuck relief valve, pump overload. Check hydraulic lines and filters.",
        "alert_pressure_instability": "HYDRAULIC PRESSURE INSTABILITY – Possible Hose Damage",
        "alert_pressure_instability_details": "High pressure fluctuation detected. Hose bulging or valve hunting suspected. Inspect hoses and control valve block.",
        "alert_fuel_leak": "RAPID FUEL DROP – Possible Fuel Theft / Leakage",
        "alert_fuel_leak_details": "Fuel dropping unusually fast. Check tank, pipelines and site security.",
        "alert_fuel_low": "LOW FUEL LEVEL – Engine Shutdown Risk",
        "alert_fuel_low_details": "Fuel is low. If ignored, engine may stop during drilling. Plan refuelling.",
        "alert_depth_slow": "DRILLING EFFICIENCY LOW – Bit Blunt / Formation Hard",
        "alert_depth_slow_details": "High energy with low depth gain. Possible blunt drill bit or very hard formation. Evaluate bit condition and weight-on-bit.",
        "table_ts": "Timestamp",
        "table_vib": "Vibration (%)",
        "table_press": "Pressure (bar)",
        "table_fuel": "Fuel Level (%)",
        "table_depth": "Depth (m)",
    },
    "ta": {
        "app_title": "ஸ்மார்ட் போர்வெல் ரிக் கண்காணிப்பு அமைப்பு",
        "app_sub": "IoT Simulation | AI அடிப்படையிலான கோளாறு கணிப்பு | பல மொழி UI",
        "rig_name": "ரிக் பெயர்",
        "rig_value": "BW-2024-RIG-01",
        "current_depth": "தற்போதைய ஆழம்",
        "machine_status": "இயந்திர நிலை",
        "status_normal": "🟢 இயல்பு",
        "status_warning": "🟡 எச்சரிக்கை",
        "status_critical": "🔴 மோசமான நிலை",
        "btn_generate": "சென்சார் தரவு உருவாக்கு",
        "section_realtime": "நேரடி சென்சார் வாசிப்புகள்",
        "sensor_vibration": "அதிர்வு",
        "sensor_pressure": "ஹைட்ராலிக் அழுத்தம்",
        "sensor_fuel": "எரிபொருள் நிலை",
        "sensor_depth": "துளை ஆழம்",
        "unit_percent": "%",
        "unit_bar": "பார்",
        "unit_meter": "மீ",
        "label_critical": "⚠️ ஆபத்து",
        "label_warning": "⚠️ எச்சரிக்கை",
        "label_normal": "✓ இயல்பு",
        "label_high": "⚠️ அதிகம்",
        "label_low": "⚠️ குறைவு",
        "label_progressing": "↓ முன்னேறுகிறது",
        "section_health": "இயந்திர ஆரோக்கிய மதிப்பெண்",
        "health_excellent": "அருமை",
        "health_good": "நன்று",
        "health_fair": "சாதாரணம்",
        "health_critical": "மிக மோசம்",
        "health_info_title": "ஆரோக்கிய மதிப்பெண் விளக்கம்:",
        "health_info_lines": [
            "90-100: அருமை – அனைத்து அமைப்பும் நன்றாக உள்ளது",
            "70-89 : நன்று – சிறிய குறைபாடுகள்",
            "50-69 : சாதாரணம் – பல எச்சரிக்கைகள், கவனம் தேவை",
            "50 க்குக் கீழே: மோசம் – உடனடி நடவடிக்கை அவசியம்"
        ],
        "health_current_status": "தற்போதைய நிலை:",
        "all_ok": "அனைத்து அமைப்புகளும் இயல்பாக செயல்படுகிறது",
        "section_ai_alerts": "AI கண்காணிப்பு எச்சரிக்கைகள்",
        "no_alerts": "எந்த எச்சரிக்கையும் இல்லை. அமைப்பு இயல்பாக செயல்படுகிறது.",
        "section_trends": "சென்சார் போக்கு & பகுப்பாய்வு",
        "tip_generate": "ட்ரெண்ட் சார்ட்ஸ் பார்க்க முதலில் 'சென்சார் தரவு உருவாக்கு' பொத்தானை அழுத்தவும்.",
        "section_history": "சென்சார் வரலாறு",
        "no_history": "இன்னும் தரவு இல்லை. 'சென்சார் தரவு உருவாக்கு' பொத்தானை அழுத்தவும்.",
        "footer_line1": "ஸ்மார்ட் போர்வெல் ரிக் கண்காணிப்பு அமைப்பு (Simulation Mode)",
        "footer_line2": "இந்த டாஷ்போர்டு simulation தரவை மட்டும் பயன்படுத்துகிறது. Production-ல் ESP32 மற்றும் உண்மை field சென்சார்கள் இணைக்கப்படும்.",
        "footer_line3": "Professional ரிக் கண்காணிப்பு மற்றும் Predictive Maintenance காக வடிவமைக்கப்பட்டது.",
        "alert_vib_gearbox_critical": "அதிக அதிர்வு – கியர்பாக்ஸ் பேரிங் சேதம் வாய்ப்பு",
        "alert_vib_gearbox_details": "அதிர்வு அதிகம். காரணம்: கியர்பாக்ஸ் பேரிங் kulai / drill bit imbalance. RPM குறைத்து drive train சோதிக்கவும்.",
        "alert_vib_bit_warning": "அதிர்வு உயர்ந்துள்ளது – ட்ரில் பிட் kulai / ஜாயிண்ட் தளர்வு",
        "alert_vib_bit_details": "சாதாரணத்தைக் காட்டிலும் அதிர்வு அதிகம். ட்ரில் பிட் kulai அல்லது drill rod joint தளர்ந்திருக்கும். Joints tight பண்ணி bit inspect பண்ணவும்.",
        "alert_pressure_pump_critical": "அதிக ஹைட்ராலிக் அழுத்தம் – பம்ப் ஒவர்லோடு / வால்வு அடைப்பு",
        "alert_pressure_pump_details": "அழுத்தம் ஆபத்தான அளவுக்கு உள்ளது. காரணம்: return line clog, relief valve block, pump overload. லைனும் filter-மும் சோதிக்கவும்.",
        "alert_pressure_instability": "ஹைட்ராலிக் அழுத்தம் மாறுபாடு – ஹோஸ் சேதம் வாய்ப்பு",
        "alert_pressure_instability_details": "அழுத்தம் அதிகம் up-down ஆகிறது. ஹோஸ் bulging / valve hunting இருக்கலாம். Hose, control valve block பார்க்கவும்.",
        "alert_fuel_leak": "விரைவான எரிபொருள் குறைவு – கசிவு / திருட்டு",
        "alert_fuel_leak_details": "எரிபொருள் சீக்கிரம் குறைகிறது. டேங்க், பைப், பாதுகாப்பு அனைத்தும் சோதிக்கவும்.",
        "alert_fuel_low": "எரிபொருள் குறைவு – எஞ்சின் நிற்கும் அபாயம்",
        "alert_fuel_low_details": "எரிபொருள் குறைவு. Ignor பன்னா எஞ்சின் துளைக்கும் நேரத்தில் நின்று போகும் வாய்ப்பு. Re-fuel திட்டமிடவும்.",
        "alert_depth_slow": "துளை துரிதம் குறைவு – பிட் kulai / கல் மிகவும் கடினம்",
        "alert_depth_slow_details": "Energy அதிகம் ஆனால் depth increment குறைவு. Drill bit blunt அல்லது formation மிகக் கடினம். Bit நிலை மற்றும் weight-on-bit check செய்யவும்.",
        "table_ts": "நேரம்",
        "table_vib": "அதிர்வு (%)",
        "table_press": "அழுத்தம் (பார்)",
        "table_fuel": "எரிபொருள் (%)",
        "table_depth": "ஆழம் (மீ)",
    },
    "hi": {
        "app_title": "स्मार्ट बोरवेल रिग मॉनिटरिंग सिस्टम",
        "app_sub": "IoT Simulation | AI आधारित खराबी भविष्यवाणी | मल्टी-लैंग्वेज UI",
        "rig_name": "रिग नाम",
        "rig_value": "BW-2024-RIG-01",
        "current_depth": "वर्तमान गहराई",
        "machine_status": "मशीन की स्थिति",
        "status_normal": "🟢 सामान्य",
        "status_warning": "🟡 चेतावनी",
        "status_critical": "🔴 गंभीर",
        "btn_generate": "सेंसर डेटा जनरेट करें",
        "section_realtime": "रीयल-टाइम सेंसर रीडिंग",
        "sensor_vibration": "कम्पन",
        "sensor_pressure": "हाइड्रोलिक प्रेशर",
        "sensor_fuel": "ईंधन स्तर",
        "sensor_depth": "ड्रिलिंग गहराई",
        "unit_percent": "%",
        "unit_bar": "बार",
        "unit_meter": "मी",
        "label_critical": "⚠️ गंभीर",
        "label_warning": "⚠️ चेतावनी",
        "label_normal": "✓ सामान्य",
        "label_high": "⚠️ अधिक",
        "label_low": "⚠️ कम",
        "label_progressing": "↓ प्रगति हो रही है",
        "section_health": "मशीन स्वास्थ्य स्कोर",
        "health_excellent": "उत्कृष्ट",
        "health_good": "अच्छा",
        "health_fair": "मध्यम",
        "health_critical": "बहुत खराब",
        "health_info_title": "स्वास्थ्य स्कोर व्याख्या:",
        "health_info_lines": [
            "90-100: उत्कृष्ट – सब सिस्टम सामान्य",
            "70-89 : अच्छा – हल्की समस्याएँ",
            "50-69 : मध्यम – कई चेतावनी, ध्यान आवश्यक",
            "50 से कम: बहुत खराब – तुरंत कार्यवाही ज़रूरी"
        ],
        "health_current_status": "वर्तमान स्थिति:",
        "all_ok": "सभी सिस्टम सामान्य रूप से काम कर रहे हैं",
        "section_ai_alerts": "AI मॉनिटरिंग अलर्ट",
        "no_alerts": "कोई अलर्ट नहीं। सिस्टम सामान्य रूप से चल रहा है।",
        "section_trends": "सेंसर ट्रेंड्स एवं विश्लेषण",
        "tip_generate": "ट्रेंड चार्ट देखने के लिए पहले 'सेंसर डेटा जनरेट करें' बटन दबाएँ।",
        "section_history": "सेंसर इतिहास",
        "no_history": "अभी तक डेटा रिकॉर्ड नहीं हुआ है. पहले 'सेंसर डेटा जनरेट करें' दबाएँ.",
        "footer_line1": "स्मार्ट बोरवेल रिग मॉनिटरिंग सिस्टम (Simulation Mode)",
        "footer_line2": "यह डैशबोर्ड सिम्युलेटेड IoT डेटा और नियम आधारित AI अलर्ट का उपयोग करता है. प्रोडक्शन में ESP32 और वास्तविक सेंसर जुड़े होंगे.",
        "footer_line3": "प्रोफेशनल रिग मॉनिटरिंग और predictive maintenance के लिए बनाया गया.",
        "alert_vib_gearbox_critical": "अधिक कम्पन – गियरबॉक्स बेयरिंग फेल होने की संभावना",
        "alert_vib_gearbox_details": "कम्पन बहुत ज़्यादा है। संभावित कारण: गियरबॉक्स बेयरिंग घिसाव / ड्रिल बिट असंतुलन। RPM घटाएँ और ड्राइव ट्रेन जाँचें।",
        "alert_vib_bit_warning": "कम्पन बढ़ा हुआ – ड्रिल बिट घिसाव / जॉइंट ढीला",
        "alert_vib_bit_details": "कम्पन सामान्य से अधिक है। ड्रिल बिट घिसा हो सकता है या ड्रिल रॉड जॉइंट ढीला। जॉइंट कसें और बिट जाँचें।",
        "alert_pressure_pump_critical": "उच्च हाइड्रोलिक प्रेशर – पंप ओवरलोड / वाल्व ब्लॉकेज",
        "alert_pressure_pump_details": "प्रेशर खतरनाक स्तर पर है। कारण: रिटर्न लाइन जाम, रिलीफ वाल्व फंसा, पंप ओवरलोड। लाइनों और फिल्टर की जांच करें।",
        "alert_pressure_instability": "हाइड्रोलिक प्रेशर अस्थिर – होज़ डैमेज संभावना",
        "alert_pressure_instability_details": "प्रेशर बहुत up-down हो रहा है। होज़ bulging या वाल्व hunting हो सकता है। होज़ और कंट्रोल वाल्व ब्लॉक जाँचें।",
        "alert_fuel_leak": "तेज़ी से ईंधन गिरना – चोरी / लीक की संभावना",
        "alert_fuel_leak_details": "ईंधन असामान्य गति से कम हो रहा है। टैंक, पाइप और सुरक्षा जाँचें।",
        "alert_fuel_low": "कम ईंधन – इंजन रुकने का जोखिम",
        "alert_fuel_low_details": "ईंधन कम है। अगर अनदेखा किया तो ड्रिलिंग के समय इंजन बंद हो सकता है। रिफ्यूल की योजना बनाएं।",
        "alert_depth_slow": "ड्रिलिंग दक्षता कम – बिट blunt / बहुत कठोर संरचना",
        "alert_depth_slow_details": "ऊर्जा अधिक है लेकिन depth gain कम है। ड्रिल बिट blunt या फॉर्मेशन बहुत कठोर। Bit condition और weight-on-bit जाँचें।",
        "table_ts": "समय",
        "table_vib": "कम्पन (%)",
        "table_press": "प्रेशर (बार)",
        "table_fuel": "ईंधन (%)",
        "table_depth": "गहराई (मी)",
    }
}

# ==================== MOBILE STYLE THEME ====================
st.markdown(
    """
    <style>
    html, body, [class*="css"]  {
        font-family: "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        background-color: #020617;
    }
    .main {
        background: radial-gradient(circle at top, #020617 0, #000000 55%);
        padding-top: 0.5rem;
    }
    .block-container {
        padding-top: 0.5rem !important;
        padding-bottom: 0.5rem !important;
        max-width: 480px;
        margin: 0 auto;
    }
    .header-box {
        border-radius: 14px;
        padding: 0.9rem 1rem;
        background: linear-gradient(135deg, #020617, #111827);
        border: 1px solid rgba(148, 163, 184, 0.5);
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.9);
    }
    .header-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #e5e7eb;
    }
    .header-sub {
        font-size: 0.72rem;
        color: #9ca3af;
        margin-top: 0.2rem;
    }
    .metric-card-pro {
        background: radial-gradient(circle at top, #020617 0%, #020617 60%);
        border-radius: 12px;
        padding: 0.8rem 0.9rem;
        border: 1px solid rgba(55, 65, 81, 0.9);
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.9);
        margin-bottom: 0.6rem;
    }
    .metric-label-pro {
        font-size: 0.75rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.3rem;
    }
    .metric-value-pro {
        font-size: 1.4rem;
        font-weight: 600;
        color: #e5e7eb;
    }
    .metric-unit-pro {
        font-size: 0.75rem;
        color: #64748b;
        margin-left: 0.25rem;
    }
    .section-title {
        margin-top: 0.8rem;
        margin-bottom: 0.4rem;
        font-size: 0.9rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #cbd5f5;
        border-bottom: 1px solid rgba(55, 65, 81, 0.9);
        padding-bottom: 0.2rem;
    }
    .divider-pro {
        height: 1px;
        margin: 0.8rem 0;
        background: linear-gradient(90deg, transparent, #4b5563, transparent);
    }
    .health-circle {
        width: 130px;
        height: 130px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0.6rem auto 0.3rem auto;
        box-shadow: 0 0 24px rgba(15, 23, 42, 1);
        border: 1px solid rgba(148, 163, 184, 0.8);
    }
    .health-excellent {
        background: radial-gradient(circle at top, #22c55e, #15803d 60%, #052e16 100%);
        color: #ecfdf5;
    }
    .health-good {
        background: radial-gradient(circle at top, #3b82f6, #1d4ed8 60%, #020617 100%);
        color: #eff6ff;
    }
    .health-warning {
        background: radial-gradient(circle at top, #f97316, #b45309 60%, #451a03 100%);
        color: #fffbeb;
    }
    .health-critical {
        background: radial-gradient(circle at top, #ef4444, #b91c1c 60%, #450a0a 100%);
        color: #fef2f2;
    }
    .alert-box-pro {
        background: linear-gradient(110deg, rgba(127,29,29,0.95), rgba(153,27,27,0.95));
        border-radius: 10px;
        border-left: 4px solid #facc15;
        padding: 0.6rem 0.75rem;
        margin-bottom: 0.35rem;
        color: #fee2e2;
        font-size: 0.78rem;
        box-shadow: 0 12px 32px rgba(15,23,42,0.95);
    }
    .alert-box-warning {
        background: linear-gradient(110deg, rgba(120,53,15,0.95), rgba(180,83,9,0.95));
        border-left: 4px solid #fde047;
        color: #fffbeb;
    }
    .alert-title {
        font-weight: 600;
        margin-bottom: 0.1rem;
    }
    .alert-detail {
        font-size: 0.75rem;
        opacity: 0.9;
    }
    .stButton > button {
        width: 100%;
        border-radius: 999px;
        padding: 0.5rem 0.8rem;
        font-size: 0.86rem;
        background: linear-gradient(135deg, #22c55e, #16a34a);
        color: #0b1120;
        border: none;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==================== SESSION STATE ====================
if "sensor_history" not in st.session_state:
    st.session_state.sensor_history = []

if "current_sensors" not in st.session_state:
    st.session_state.current_sensors = {
        "vibration": 22.0,
        "pressure": 170.0,
        "fuel_level": 80.0,
        "drilling_depth": 120.0,
    }

if "lang" not in st.session_state:
    st.session_state.lang = "en"

# ==================== LANGUAGE SELECTOR (TOP) ====================
top_col1, top_col2 = st.columns([3, 2])
with top_col2:
    lang = st.selectbox(
        " ",
        options=["en", "ta", "hi"],
        index=["en", "ta", "hi"].index(st.session_state.lang),
        format_func=lambda x: {"en": "English", "ta": "தமிழ்", "hi": "हिन्दी"}[x],
        label_visibility="collapsed",
    )
    st.session_state.lang = lang

T = LANG_PACK[st.session_state.lang]

with top_col1:
    st.markdown(
        f"""
        <div class="header-box">
            <div class="header-title">⛏️ {T['app_title']}</div>
            <div class="header-sub">{T['app_sub']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

# ==================== SIMULATION ====================
def generate_sensor_data():
    c = st.session_state.current_sensors
    vibration = np.clip(c["vibration"] + np.random.uniform(-8, 14), 0, 100)
    pressure = np.clip(c["pressure"] + np.random.uniform(-18, 18), 80, 290)
    fuel_level = np.clip(c["fuel_level"] + np.random.uniform(-4, 1.5), 5, 100)
    drilling_depth = c["drilling_depth"] + np.random.uniform(0.4, 2.5)

    st.session_state.current_sensors = {
        "vibration": round(vibration, 2),
        "pressure": round(pressure, 2),
        "fuel_level": round(fuel_level, 2),
        "drilling_depth": round(drilling_depth, 2),
    }

    st.session_state.sensor_history.append(
        {
            "timestamp": datetime.now(),
            "vibration": st.session_state.current_sensors["vibration"],
            "pressure": st.session_state.current_sensors["pressure"],
            "fuel_level": st.session_state.current_sensors["fuel_level"],
            "drilling_depth": st.session_state.current_sensors["drilling_depth"],
        }
    )
    if len(st.session_state.sensor_history) > 80:
        st.session_state.sensor_history = st.session_state.sensor_history[-80:]

# ==================== ALERTS & HEALTH ====================
def analyze_sensors_and_generate_alerts():
    s = st.session_state.current_sensors
    history = st.session_state.sensor_history
    alerts = []

    if s["vibration"] >= 70:
        alerts.append(
            {"severity": "critical", "message": T["alert_vib_gearbox_critical"],
             "details": T["alert_vib_gearbox_details"], "code": "VIB_GEARBOX"}
        )
    elif s["vibration"] >= 50:
        alerts.append(
            {"severity": "warning", "message": T["alert_vib_bit_warning"],
             "details": T["alert_vib_bit_details"], "code": "VIB_BIT"}
        )

    if len(history) >= 3:
        recent_press = [h["pressure"] for h in history[-5:]]
        variance = float(np.std(recent_press))
    else:
        variance = 0.0

    if s["pressure"] >= 260:
        alerts.append(
            {"severity": "critical", "message": T["alert_pressure_pump_critical"],
             "details": T["alert_pressure_pump_details"], "code": "PRESS_PUMP_HIGH"}
        )
    elif variance > 35:
        alerts.append(
            {"severity": "warning", "message": T["alert_pressure_instability"],
             "details": T["alert_pressure_instability_details"], "code": "PRESS_HOSE_INSTABLE"}
        )

    if len(history) >= 4:
        recent_fuel = [h["fuel_level"] for h in history[-4:]]
        drop = recent_fuel[0] - recent_fuel[-1]
        if drop > 15:
            alerts.append(
                {"severity": "critical", "message": T["alert_fuel_leak"],
                 "details": T["alert_fuel_leak_details"], "code": "FUEL_LEAK"}
            )

    if s["fuel_level"] < 18:
        alerts.append(
            {"severity": "warning", "message": T["alert_fuel_low"],
             "details": T["alert_fuel_low_details"], "code": "FUEL_LOW"}
        )

    if len(history) >= 4 and s["vibration"] > 55:
        last_depths = [h["drilling_depth"] for h in history[-4:]]
        depth_gain = last_depths[-1] - last_depths[0]
        if depth_gain < 1.0:
            alerts.append(
                {"severity": "warning", "message": T["alert_depth_slow"],
                 "details": T["alert_depth_slow_details"], "code": "BIT_EFFICIENCY_LOW"}
            )

    return alerts

def calculate_health_score(alerts):
    s = st.session_state.current_sensors
    score = 100
    if s["vibration"] >= 75:
        score -= 35
    elif s["vibration"] >= 60:
        score -= 20
    elif s["vibration"] >= 50:
        score -= 10

    if s["pressure"] >= 270:
        score -= 25
    elif s["pressure"] >= 250:
        score -= 15

    if s["fuel_level"] < 12:
        score -= 15
    elif s["fuel_level"] < 22:
        score -= 8

    crit = sum(1 for a in alerts if a["severity"] == "critical")
    warn = sum(1 for a in alerts if a["severity"] == "warning")
    score -= crit * 25
    score -= warn * 8
    return max(0, min(100, score))

def create_line_chart(y_key, title, y_label, color):
    if len(st.session_state.sensor_history) < 2:
        return None
    df = pd.DataFrame(st.session_state.sensor_history)
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df[y_key],
            mode="lines+markers",
            line=dict(color=color, width=2.5),
            marker=dict(size=5, color="#f9fafb"),
        )
    )
    fig.update_layout(
        title=title,
        xaxis_title="Time",
        yaxis_title=y_label,
        template="plotly_dark",
        height=320,
        margin=dict(l=25, r=10, t=35, b=35),
        plot_bgcolor="#020617",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e5e7eb", size=11),
    )
    return fig

# ==================== MAIN (MOBILE LAYOUT) ====================
def main():
    s = st.session_state.current_sensors
    alerts = analyze_sensors_and_generate_alerts()
    health = calculate_health_score(alerts)

    # Rig info cards
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["rig_name"]}</div>'
        f'<div class="metric-value-pro">{T["rig_value"]}</div>'
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["current_depth"]}</div>'
        f'<div class="metric-value-pro">{s["drilling_depth"]:.1f}'
        f'<span class="metric-unit-pro">{T["unit_meter"]}</span></div>'
        "</div>",
        unsafe_allow_html=True,
    )

    if health >= 80:
        status_html = T["status_normal"]
    elif health >= 50:
        status_html = T["status_warning"]
    else:
        status_html = T["status_critical"]
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["machine_status"]}</div>'
        f'<div class="metric-value-pro">{status_html}</div>'
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    st.button(f"🔄 {T['btn_generate']}", use_container_width=True, on_click=generate_sensor_data)

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # Real-time sensor cards
    st.markdown(
        f'<div class="section-title">📊 {T["section_realtime"]}</div>',
        unsafe_allow_html=True,
    )

    # Vibration
    if s["vibration"] >= 70:
        label = T["label_critical"]; col = "#f97373"
    elif s["vibration"] >= 50:
        label = T["label_warning"]; col = "#facc15"
    else:
        label = T["label_normal"]; col = "#22c55e"
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["sensor_vibration"]}</div>'
        f'<div class="metric-value-pro">{s["vibration"]:.1f}'
        f'<span class="metric-unit-pro">{T["unit_percent"]}</span></div>'
        f'<span style="color:{col}; font-size:0.8rem; font-weight:600;">{label}</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    # Pressure
    if s["pressure"] >= 250:
        label = T["label_high"]; col = "#facc15"
    else:
        label = T["label_normal"]; col = "#22c55e"
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["sensor_pressure"]}</div>'
        f'<div class="metric-value-pro">{s["pressure"]:.1f}'
        f'<span class="metric-unit-pro">{T["unit_bar"]}</span></div>'
        f'<span style="color:{col}; font-size:0.8rem; font-weight:600;">{label}</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    # Fuel
    if s["fuel_level"] < 18:
        label = T["label_low"]; col = "#f97373"
    else:
        label = T["label_normal"]; col = "#22c55e"
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["sensor_fuel"]}</div>'
        f'<div class="metric-value-pro">{s["fuel_level"]:.1f}'
        f'<span class="metric-unit-pro">{T["unit_percent"]}</span></div>'
        f'<span style="color:{col}; font-size:0.8rem; font-weight:600;">{label}</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    # Depth
    st.markdown(
        '<div class="metric-card-pro">'
        f'<div class="metric-label-pro">{T["sensor_depth"]}</div>'
        f'<div class="metric-value-pro">{s["drilling_depth"]:.1f}'
        f'<span class="metric-unit-pro">{T["unit_meter"]}</span></div>'
        f'<span style="color:#60a5fa; font-size:0.78rem;">{T["label_progressing"]}</span>'
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # Health
    st.markdown(
        f'<div class="section-title">❤️ {T["section_health"]}</div>',
        unsafe_allow_html=True,
    )
    if health >= 85:
        cclass = "health-excellent"; htext = T["health_excellent"]
    elif health >= 65:
        cclass = "health-good"; htext = T["health_good"]
    elif health >= 45:
        cclass = "health-warning"; htext = T["health_fair"]
    else:
        cclass = "health-critical"; htext = T["health_critical"]

    st.markdown(
        f'<div class="health-circle {cclass}">{health:.0f}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div style="text-align:center; color:#e5e7eb; font-weight:600; margin-bottom:0.4rem;">{htext}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(f"**{T['health_info_title']}**")
    for line in T["health_info_lines"]:
        st.markdown(f"- {line}")
    st.markdown(f"**{T['health_current_status']}**")
    if health >= 80 and not alerts:
        st.success(T["all_ok"])
    else:
        if s["vibration"] >= 50:
            st.warning(f"• {T['sensor_vibration']} : {s['vibration']:.1f}{T['unit_percent']}")
        if s["pressure"] >= 250:
            st.warning(f"• {T['sensor_pressure']} : {s['pressure']:.1f}{T['unit_bar']}")
        if s["fuel_level"] < 22:
            st.warning(f"• {T['sensor_fuel']} : {s['fuel_level']:.1f}{T['unit_percent']}")

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # AI Alerts
    st.markdown(
        f'<div class="section-title">🚨 {T["section_ai_alerts"]}</div>',
        unsafe_allow_html=True,
    )
    if alerts:
        for a in alerts:
            box_class = "alert-box-pro"
            if a["severity"] == "warning":
                box_class += " alert-box-warning"
            st.markdown(
                f"""
                <div class="{box_class}">
                    <div class="alert-title">{a['message']}</div>
                    <div class="alert-detail">{a['details']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.success(T["no_alerts"])

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # Trends (one chart per row)
    st.markdown(
        f'<div class="section-title">📈 {T["section_trends"]}</div>',
        unsafe_allow_html=True,
    )
    if len(st.session_state.sensor_history) >= 2:
        fig_v = create_line_chart(
            "vibration", f"{T['sensor_vibration']} Trend", f"{T['sensor_vibration']} ({T['unit_percent']})", "#f97316"
        )
        if fig_v:
            st.plotly_chart(fig_v, use_container_width=True)

        fig_p = create_line_chart(
            "pressure", f"{T['sensor_pressure']} Trend", f"{T['sensor_pressure']} ({T['unit_bar']})", "#38bdf8"
        )
        if fig_p:
            st.plotly_chart(fig_p, use_container_width=True)

        fig_f = create_line_chart(
            "fuel_level", f"{T['sensor_fuel']} Trend", f"{T['sensor_fuel']} ({T['unit_percent']})", "#eab308"
        )
        if fig_f:
            st.plotly_chart(fig_f, use_container_width=True)

        fig_d = create_line_chart(
            "drilling_depth", f"{T['sensor_depth']} Trend", f"{T['sensor_depth']} ({T['unit_meter']})", "#22c55e"
        )
        if fig_d:
            st.plotly_chart(fig_d, use_container_width=True)
    else:
        st.info(f"💡 {T['tip_generate']}")

    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # History
    st.markdown(
        f'<div class="section-title">📋 {T["section_history"]}</div>',
        unsafe_allow_html=True,
    )
    if len(st.session_state.sensor_history) > 0:
        df = pd.DataFrame(st.session_state.sensor_history).copy()
        df["timestamp"] = df["timestamp"].dt.strftime("%d-%m %H:%M")
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info(T["no_history"])

    st.markdown("---")
    st.markdown(f"**{T['footer_line1']}**")
    st.markdown(T["footer_line2"])
    st.markdown(T["footer_line3"])


if __name__ == "__main__":
    main()
