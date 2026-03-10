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

# ==================== LANGUAGE PACK ====================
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
        "alert_vib_gearbox_root": [
            "Excessive wear / pitting on gearbox bearings",
            "Bent drill rod causing imbalance",
            "Misalignment between engine, gearbox and pump",
        ],
        "alert_vib_gearbox_actions": [
            "Immediately reduce RPM and stop drilling operation",
            "Touch-check gearbox housing for abnormal temperature & vibration",
            "Inspect gearbox oil level and contamination, top-up/replace if needed",
            "Check drill rod straightness and coupling tightness",
        ],
        "alert_vib_bit_root": [
            "Drill bit cutting edges are worn or chipped",
            "Loose drill rod joints or couplings",
            "Incorrect weight on bit or feed rate",
        ],
        "alert_vib_bit_actions": [
            "Inspect drill bit for wear and replace if required",
            "Tighten all drill rod joints and couplings",
            "Optimize feed rate and weight on bit based on formation",
        ],
        "alert_pressure_pump_root": [
            "Relief valve stuck or not opening at set pressure",
            "Return line blockage or clogged filter",
            "Pump overloaded due to jammed actuators or valves",
        ],
        "alert_pressure_pump_actions": [
            "Reduce hydraulic load and put system in neutral",
            "Inspect and clean return line filters and strainers",
            "Test relief valve operation and reset if needed",
            "Check for any seized cylinders or valves in hydraulic circuit",
        ],
        "alert_pressure_instability_root": [
            "Hose bulging or partial internal blockage",
            "Control valve hunting or rapidly changing positions",
            "Air trapped in hydraulic circuit",
        ],
        "alert_pressure_instability_actions": [
            "Visually inspect hoses for bulges, leaks or cracks",
            "Slowly operate control levers and observe pressure response",
            "Bleed trapped air from high points of the hydraulic circuit",
        ],
        "alert_fuel_leak_root": [
            "Visible fuel leakage from tank or hose",
            "Unauthorised fuel withdrawal / theft at site",
            "Return line or injector leak back to tank",
        ],
        "alert_fuel_leak_actions": [
            "Stop engine, check for visible wet spots under rig",
            "Lock fuel cap and verify tank level manually",
            "Inspect fuel hoses, clamps and filter bowl for leaks",
        ],
        "alert_fuel_low_root": [
            "Tank nearing empty during continuous drilling",
            "Improper fuel planning for shift duration",
        ],
        "alert_fuel_low_actions": [
            "Plan immediate refuelling before next drilling cycle",
            "Avoid operating at full load with very low fuel level",
        ],
        "alert_depth_slow_root": [
            "Bit is blunt and not cutting efficiently",
            "Formation is extremely hard or abrasive",
            "Insufficient weight on bit or wrong RPM",
        ],
        "alert_depth_slow_actions": [
            "Inspect bit condition and replace if cutting structure is dull",
            "Adjust weight on bit and RPM based on lithology",
            "Consider using different bit type suitable for hard formation",
        ],
        "table_ts": "Timestamp",
        "table_vib": "Vibration (%)",
        "table_press": "Pressure (bar)",
        "table_fuel": "Fuel Level (%)",
        "table_depth": "Depth (m)",
        "expander_title": "See full diagnosis & actions",
        "expander_causes": "Possible Root Causes",
        "expander_actions": "Recommended Actions",
        "nav_overview": "Overview",
        "nav_sensors": "Sensors",
        "nav_trends": "Trends",
        "nav_history": "History",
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
        "alert_vib_bit_details": "சாதாரணத்தை விட அதிர்வு உயர்ந்துள்ளது. ட்ரில் பிட் kulai அல்லது drill rod joint தளர்வு இருக்கலாம்.",
        "alert_pressure_pump_critical": "அதிக ஹைட்ராலிக் அழுத்தம் – பம்ப் ஒவர்லோடு / வால்வு அடைப்பு",
        "alert_pressure_pump_details": "அழுத்தம் ஆபத்தான அளவுக்கு உள்ளது. return line clog / relief valve jam / pump overload இருக்கலாம்.",
        "alert_pressure_instability": "ஹைட்ராலிக் அழுத்தம் மாறுபாடு – ஹோஸ் சேதம் வாய்ப்பு",
        "alert_pressure_instability_details": "அழுத்தம் அதிகம் up-down ஆகிறது. ஹோஸ் bulging அல்லது valve hunting இருக்கலாம்.",
        "alert_fuel_leak": "விரைவான எரிபொருள் குறைவு – கசிவு / திருட்டு",
        "alert_fuel_leak_details": "எரிபொருள் சீக்கிரம் குறைகிறது. டேங்க், பைப் மற்றும் பாதுகாப்பு அனைத்தும் சோதிக்கவும்.",
        "alert_fuel_low": "எரிபொருள் குறைவு – எஞ்சின் நிற்கும் அபாயம்",
        "alert_fuel_low_details": "எரிபொருள் குறைவு. நேரம் காத்து விடாமல் refuel செய்யவும்.",
        "alert_depth_slow": "துளை துரிதம் குறைவு – பிட் kulai / கல் மிகவும் கடினம்",
        "alert_depth_slow_details": "Energy அதிகம் ஆனால் ஆழம் progress குறைவு. Drill bit blunt அல்லது formation மிகவும் கடினம்.",
        "alert_vib_gearbox_root": [
            "கியர்பாக்ஸ் பேரிங் அதிக kulai / pitting",
            "வளைந்த drill rod imbalance உருவாக்குகிறது",
            "என்ஜின் – கியர்பாக்ஸ் – பம்ப் alignment பிழை",
        ],
        "alert_vib_gearbox_actions": [
            "உடனே RPM குறைத்து drilling நிறுத்தவும்",
            "கியர்பாக்ஸ் housing ஐ கை வைத்து வெப்பம் / அதிர்வு check செய்யவும்",
            "கியர்பாக்ஸ் எண்ணெய் அளவு மற்றும் colour பார்த்து தேவையானால் மாற்றவும்",
            "drill rod நேராக இருக்கிறதா, coupling நன்றாக tight உள்ளதா பார்க்கவும்",
        ],
        "alert_vib_bit_root": [
            "ட்ரில் பிட் cutting edge அதிக kulai",
            "drill rod joints / coupling தளர்வு",
            "சரியான weight-on-bit / feed rate இல்லாமை",
        ],
        "alert_vib_bit_actions": [
            "ட்ரில் பிட் எடுத்துப் பார்த்து kulai இருந்தால் மாற்றவும்",
            "அனைத்து joints மற்றும் coupling‑ஐ நன்றாக இறுக்கவும்",
            "formation பார்க்கும் போது weight-on-bit மற்றும் feed‑ஐ adjust செய்யவும்",
        ],
        "alert_pressure_pump_root": [
            "Relief valve jam ஆகி open ஆகவில்லை",
            "Return line அல்லது filter அடைப்பு",
            "ஜாம் ஆன actuators / valves காரணமாக pump overload",
        ],
        "alert_pressure_pump_actions": [
            "Hydraulic load குறைத்து system neutral‑க்கு மாற்றவும்",
            "Return line filter / strainer சுத்தம் செய்யவும்",
            "Relief valve operation check செய்து தேவையானால் reset செய்யவும்",
            "Circuit‑ல jam ஆன cylinders / valves இருக்கா check செய்யவும்",
        ],
        "alert_pressure_instability_root": [
            "ஹோஸ் bulging / உள்ளே partial blockage",
            "Control valve hunting / வேகமாக position change",
            "Hydraulic circuit‑ல் காற்று இருப்பது",
        ],
        "alert_pressure_instability_actions": [
            "ஹோஸ் முழுவதும் bulge, leak, crack இருகிறதா visually inspect செய்யவும்",
            "Control levers slow‑ஆ ஒத்தி pressure response observe செய்யவும்",
            "High point‑ல bleed screw மூலம் air வெளியே விடவும்",
        ],
        "alert_fuel_leak_root": [
            "டேங்க் அல்லது hose‑ல தெளிவான fuel leak",
            "சைட்டில் unauthorized fuel theft",
            "Return line / injector leak back to tank",
        ],
        "alert_fuel_leak_actions": [
            "என்ஜின் நிறுத்தி rig கீழே wet spot இருக்கா பார்க்கவும்",
            "Fuel cap lock பண்ணி manual level check செய்யவும்",
            "Fuel hose, clamp, filter bowl leak காக inspect செய்யவும்",
        ],
        "alert_fuel_low_root": [
            "தொடர்ந்த drilling‑ல் டேங்க் empty ஆகப் போகிறது",
            "Shift duration‑க்கு சரியான fuel planning இல்லாமை",
        ],
        "alert_fuel_low_actions": [
            "அடுத்த drilling cycle க்கு முன்னாடி refuel திட்டமிடவும்",
            "Fuel மிகவும் குறைவு இருக்கும் போது full load avoid செய்யவும்",
        ],
        "alert_depth_slow_root": [
            "Drill bit blunt ஆகி cut செய்ய மாட்டது",
            "Formation மிகவும் கடினம் / abrasive",
            "Weight-on-bit குறைவு அல்லது தவறான RPM",
        ],
        "alert_depth_slow_actions": [
            "Bit எடுத்துப் பார்த்து cutting structure dull இருந்தால் மாற்றவும்",
            "Lithology பார்த்து weight-on-bit, RPM adjust பண்ணவும்",
            "Hard formation க்கு ஏற்ற வேறு bit type consider செய்யவும்",
        ],
        "table_ts": "நேரம்",
        "table_vib": "அதிர்வு (%)",
        "table_press": "அழுத்தம் (பார்)",
        "table_fuel": "எரிபொருள் (%)",
        "table_depth": "ஆழம் (மீ)",
        "expander_title": "முழு டயக்னோசிஸ் & நடவடிக்கைகள்",
        "expander_causes": "சாத்தியமான காரணங்கள்",
        "expander_actions": "பரிந்துரைக்கப்பட்ட நடவடிக்கைகள்",
        "nav_overview": "Overview",
        "nav_sensors": "Sensors",
        "nav_trends": "Trends",
        "nav_history": "History",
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
        "alert_vib_gearbox_root": [
            "गियरबॉक्स बेयरिंग में अधिक घिसाव / पिटिंग",
            "मुड़ा हुआ ड्रिल रॉड जिससे imbalance",
            "इंजन, गियरबॉक्स और पंप में misalignment",
        ],
        "alert_vib_gearbox_actions": [
            "तुरंत RPM कम करके ड्रिलिंग रोकें",
            "गियरबॉक्स हाउसिंग को हाथ से छूकर तापमान और कम्पन जाँचें",
            "गियरबॉक्स ऑयल लेवल और contamination जाँचकर जरूरत हो तो बदलें",
            "ड्रिल रॉड सीधी है और कपलिंग टाइट है या नहीं, जाँचें",
        ],
        "alert_vib_bit_root": [
            "ड्रिल बिट के cutting edges घिसे या chipped हैं",
            "ड्रिल रॉड जॉइंट / कपलिंग ढीले हैं",
            "गलत weight-on-bit या feed rate",
        ],
        "alert_vib_bit_actions": [
            "ड्रिल बिट का निरीक्षण करें और ज़रूरत हो तो बदलें",
            "सभी जॉइंट और कपलिंग को कसें",
            "फॉर्मेशन के अनुसार feed rate और weight-on-bit सेट करें",
        ],
        "alert_pressure_pump_root": [
            "रिलीफ वाल्व जाम है या सही pressure पर नहीं खुल रहा",
            "रिटर्न लाइन या फिल्टर में blockage",
            "जाम actuators / valves की वजह से पंप overload",
        ],
        "alert_pressure_pump_actions": [
            "हाइड्रोलिक load कम कर system को neutral में रखें",
            "रिटर्न लाइन फिल्टर व स्ट्रेनर साफ करें",
            "रिलीफ वाल्व की working जाँचें और जरूरत हो तो reset करें",
            "सर्किट में फंसे सिलिंडर या वाल्व देखें",
        ],
        "alert_pressure_instability_root": [
            "होज bulging या अंदर partial blockage",
            "कंट्रोल वाल्व hunting / तेजी से position change",
            "सर्किट में फंसी हुई हवा",
        ],
        "alert_pressure_instability_actions": [
            "होज में bulge, leak या crack है क्या, विजुअली देखें",
            "कंट्रोल लीवर धीरे‑धीरे चलाकर pressure response देखें",
            "ऊपरी पॉइंट से एयर bleed करें",
        ],
        "alert_fuel_leak_root": [
            "टैंक या होज से दिखने वाला ईंधन रिसाव",
            "साइट पर fuel theft",
            "रिटर्न लाइन / injector से टैंक में leak back",
        ],
        "alert_fuel_leak_actions": [
            "इंजन बंद करें और रिग के नीचे गीली जगह देखें",
            "फ्यूल कैप लॉक करके मैन्युअली लेवल जाँचें",
            "फ्यूल होज, क्लैंप और फिल्टर बाउल में लीकेज देखें",
        ],
        "alert_fuel_low_root": [
            "लगातार ड्रिलिंग में टैंक लगभग खाली",
            "शिफ्ट के लिए fuel planning ठीक नहीं",
        ],
        "alert_fuel_low_actions": [
            "अगले ड्रिलिंग cycle से पहले refuel की योजना बनाएं",
            "बहुत कम fuel पर full load से बचें",
        ],
        "alert_depth_slow_root": [
            "ड्रिल बिट blunt है",
            "formation बहुत कठोर / abrasive है",
            "weight-on-bit कम या RPM गलत है",
        ],
        "alert_depth_slow_actions": [
            "बिट की cutting structure जाँचकर जरूरत हो तो बदलें",
            "लिथोलॉजी के अनुसार weight-on-bit और RPM adjust करें",
            "कठोर formation के लिए उपयुक्त बिट टाइप use करें",
        ],
        "table_ts": "समय",
        "table_vib": "कम्पन (%)",
        "table_press": "प्रेशर (बार)",
        "table_fuel": "ईंधन (%)",
        "table_depth": "गहराई (मी)",
        "expander_title": "पूरा निदान व कार्रवाइयाँ देखें",
        "expander_causes": "संभावित कारण",
        "expander_actions": "अनुशंसित कार्रवाइयाँ",
        "nav_overview": "Overview",
        "nav_sensors": "Sensors",
        "nav_trends": "Trends",
        "nav_history": "History",
    },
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

if "cat" not in st.session_state:
    st.session_state.cat = "Overview"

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

# ==================== CATEGORY NAVIGATION (SLIDE FEEL) ====================
nav_c1, nav_c2, nav_c3, nav_c4 = st.columns(4)
with nav_c1:
    if st.button(T["nav_overview"]):
        st.session_state.cat = "Overview"
with nav_c2:
    if st.button(T["nav_sensors"]):
        st.session_state.cat = "Sensors"
with nav_c3:
    if st.button(T["nav_trends"]):
        st.session_state.cat = "Trends"
with nav_c4:
    if st.button(T["nav_history"]):
        st.session_state.cat = "History"

current_cat = st.session_state.cat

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

# ==================== ALERTS & HEALTH (detailed structure) ====================
def analyze_sensors_and_generate_alerts():
    s = st.session_state.current_sensors
    history = st.session_state.sensor_history
    alerts = []

    # Vibration – Gearbox / drill string
    if s["vibration"] >= 70:
        alerts.append(
            {
                "severity": "critical",
                "component": "Gearbox & Drill String",
                "message": T["alert_vib_gearbox_critical"],
                "root_cause": T["alert_vib_gearbox_root"],
                "actions": T["alert_vib_gearbox_actions"],
                "code": "VIB_GEARBOX",
            }
        )
    elif s["vibration"] >= 50:
        alerts.append(
            {
                "severity": "warning",
                "component": "Drill Bit & Joints",
                "message": T["alert_vib_bit_warning"],
                "root_cause": T["alert_vib_bit_root"],
                "actions": T["alert_vib_bit_actions"],
                "code": "VIB_BIT",
            }
        )

    # Pressure – Pump / hose / valve
    if len(history) >= 3:
        recent_press = [h["pressure"] for h in history[-5:]]
        variance = float(np.std(recent_press))
    else:
        variance = 0.0

    if s["pressure"] >= 260:
        alerts.append(
            {
                "severity": "critical",
                "component": "Hydraulic Pump & Relief Valve",
                "message": T["alert_pressure_pump_critical"],
                "root_cause": T["alert_pressure_pump_root"],
                "actions": T["alert_pressure_pump_actions"],
                "code": "PRESS_PUMP_HIGH",
            }
        )
    elif variance > 35:
        alerts.append(
            {
                "severity": "warning",
                "component": "Hydraulic Hoses & Control Valve",
                "message": T["alert_pressure_instability"],
                "root_cause": T["alert_pressure_instability_root"],
                "actions": T["alert_pressure_instability_actions"],
                "code": "PRESS_HOSE_INSTABLE",
            }
        )

    # Fuel – Tank / pipeline
    if len(history) >= 4:
        recent_fuel = [h["fuel_level"] for h in history[-4:]]
        drop = recent_fuel[0] - recent_fuel[-1]
        if drop > 15:
            alerts.append(
                {
                    "severity": "critical",
                    "component": "Fuel Tank & Lines",
                    "message": T["alert_fuel_leak"],
                    "root_cause": T["alert_fuel_leak_root"],
                    "actions": T["alert_fuel_leak_actions"],
                    "code": "FUEL_LEAK",
                }
            )

    if s["fuel_level"] < 18:
        alerts.append(
            {
                "severity": "warning",
                "component": "Engine Fuel System",
                "message": T["alert_fuel_low"],
                "root_cause": T["alert_fuel_low_root"],
                "actions": T["alert_fuel_low_actions"],
                "code": "FUEL_LOW",
            }
        )

    # Depth / efficiency
    if len(history) >= 4 and s["vibration"] > 55:
        last_depths = [h["drilling_depth"] for h in history[-4:]]
        depth_gain = last_depths[-1] - last_depths[0]
        if depth_gain < 1.0:
            alerts.append(
                {
                    "severity": "warning",
                    "component": "Drill Bit & Formation",
                    "message": T["alert_depth_slow"],
                    "root_cause": T["alert_depth_slow_root"],
                    "actions": T["alert_depth_slow_actions"],
                    "code": "BIT_EFFICIENCY_LOW",
                }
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

# ==================== MAIN (MOBILE, CATEGORY-WISE) ====================
def main():
    s = st.session_state.current_sensors
    alerts = analyze_sensors_and_generate_alerts()
    health = calculate_health_score(alerts)
    cat = st.session_state.cat

    # Generate button – top level (all categories)
    st.button(f"🔄 {T['btn_generate']}", use_container_width=True, on_click=generate_sensor_data)
    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)

    # -------- Overview --------
    if cat == "Overview":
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

    # -------- Sensors --------
    if cat == "Sensors":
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

    # -------- Trends --------
    if cat == "Trends":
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

    # -------- History --------
    if cat == "History":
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

    # ===== AI Alerts (always visible below) =====
    st.markdown('<div class="divider-pro"></div>', unsafe_allow_html=True)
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
                    <div class="alert-detail"><b>Component:</b> {a['component']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            with st.expander(T["expander_title"]):
                st.markdown(f"**{T['expander_causes']}**")
                for rc in a["root_cause"]:
                    st.markdown(f"- {rc}")
                st.markdown(f"**{T['expander_actions']}**")
                for step in a["actions"]:
                    st.markdown(f"- {step}")
    else:
        st.success(T["no_alerts"])

    st.markdown("---")
    st.markdown(f"**{T['footer_line1']}**")
    st.markdown(T["footer_line2"])
    st.markdown(T["footer_line3"])


if __name__ == "__main__":
    main()
