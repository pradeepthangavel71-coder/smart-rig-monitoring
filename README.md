# 🏗️ Smart Borewell Rig Monitoring System

A professional IoT-based monitoring dashboard for borewell drilling rigs with real-time sensor monitoring, AI-powered alerts, health scoring, and data visualization.

## 📋 Features

### 1. **Real-Time Sensor Monitoring**
   - **Vibration Sensor**: Monitors drilling rig vibration levels (0-100%)
   - **Hydraulic Pressure Sensor**: Tracks system pressure (0-300 bar)
   - **Fuel Level Sensor**: Monitors fuel consumption (0-100%)
   - **Drilling Depth Sensor**: Tracks drilling progress (meters)

### 2. **AI-Based Alert System**
   - High vibration detection (>60%)
   - Hydraulic pressure instability monitoring
   - Fuel leakage/theft detection
   - Drilling efficiency analysis
   - Low fuel warnings
   - System pressure alerts

### 3. **Machine Health Scoring**
   - Comprehensive health score (0-100)
   - Color-coded status indicators (Normal/Warning/Critical)
   - Health breakdown analysis
   - Predictive issue detection

### 4. **Advanced Data Visualization**
   - Vibration trend charts with threshold lines
   - Hydraulic pressure analysis
   - Fuel consumption tracking
   - Drilling depth progress monitoring
   - Historical data tables

### 5. **Professional Dashboard**
   - Industrial-themed UI with dark mode
   - Real-time metric cards
   - Color-coded status badges
   - Responsive design for all screen sizes
   - Animated alerts with visual emphasis

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Required Libraries
```bash
pip install streamlit pandas numpy plotly
```

### Step 2: Download the Application
Save the `app.py` file to your desired directory.

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📊 How to Use

### Generating Sensor Data
1. Click the **"🔄 Generate Sensor Data"** button
2. The system will simulate realistic sensor readings
3. Historical data will accumulate for trend analysis
4. Click multiple times to build trend data for charts

### Understanding the Dashboard

#### Rig Information Section
- **Rig Name**: Unique identifier for the drilling rig
- **Current Depth**: Current drilling depth in meters
- **Machine Status**: Overall system status (🟢 Normal/🟡 Warning/🔴 Critical)

#### Real-Time Sensor Readings
Four metric cards showing current values:
- **Vibration Level**: Drill bit vibration intensity
- **Hydraulic Pressure**: System pressure in bar
- **Fuel Level**: Remaining fuel percentage
- **Drilling Depth**: Total depth achieved

#### Machine Health Score
- **90-100**: ✅ Excellent - All systems nominal
- **70-89**: 🟢 Good - Minor issues detected
- **50-69**: 🟡 Fair - Multiple warnings, attention needed
- **Below 50**: 🔴 Critical - Immediate action required

#### AI Monitoring Alerts
Real-time alerts displayed as:
- **Critical Alerts** (🔴): Immediate action required
- **Warning Alerts** (🟡): Monitor closely and plan maintenance

#### Sensor Trends & Analytics
Four interactive charts showing historical trends:
1. **Vibration Trend**: Helps identify mechanical issues
2. **Hydraulic Pressure**: Detects system stress
3. **Fuel Consumption**: Tracks operational costs
4. **Drilling Depth Progress**: Monitors project completion

#### Detailed Sensor History
Complete data table with all recorded measurements and timestamps

## 🧠 AI Alert Logic

### Alert 1: High Vibration Detection
```
IF vibration > 60:
    ALERT: "High Vibration – Possible Drill Bit Damage"
ELSEIF vibration > 45:
    ALERT: "Elevated Vibration – Monitor Closely"
```

### Alert 2: Hydraulic Pressure Instability
```
IF pressure_variance > 40 bar:
    ALERT: "Hydraulic Pressure Instability"
    ACTION: Check hydraulic system integrity
```

### Alert 3: Fuel Leakage/Theft Detection
```
IF fuel_drop_rate > 15% in 3 readings:
    ALERT: "Rapid Fuel Consumption – Possible Theft/Leakage"
    ACTION: Investigate immediately
```

### Alert 4: Drilling Efficiency Problem
```
IF vibration > 50 AND depth_progress < 1 meter:
    ALERT: "Drilling Efficiency Problem"
    ACTION: Check drilling parameters and drill bit condition
```

### Alert 5: Low Fuel Warning
```
IF fuel_level < 20%:
    ALERT: "Low Fuel Level – Refueling Required"
    ACTION: Plan refueling operations
```

### Alert 6: High Pressure Warning
```
IF pressure > 250 bar:
    ALERT: "High Hydraulic Pressure – System Stress"
    ACTION: Monitor system closely
```

## 📈 Understanding Sensor Data

### Vibration Level (0-100%)
- **0-30%**: Normal operating range
- **30-45%**: Slightly elevated, monitor closely
- **45-60%**: Warning level, potential issues
- **60-100%**: Critical, immediate inspection needed

### Hydraulic Pressure (0-300 bar)
- **0-180**: Normal operating range
- **180-250**: Acceptable range
- **250+**: High pressure, system stress

### Fuel Level (0-100%)
- **75-100%**: Optimal
- **50-75%**: Normal consumption
- **20-50%**: Plan refueling
- **0-20%**: Critical, refuel immediately

### Drilling Depth (meters)
- Increases as drilling progresses
- Rate of progress indicates drilling efficiency
- Abnormal progress combined with high vibration indicates issues

## 💾 Data Persistence

The application stores:
- Last 50 sensor readings in memory
- Complete alert history
- Current sensor values
- Timestamp for all measurements

**Note**: Data persists only during the current session. On restart, the system resets.

To save data permanently, you can extend the application to:
1. Use a database (SQLite, PostgreSQL)
2. Write to CSV files
3. Connect to cloud services (AWS, Azure, Google Cloud)

## 🔧 Customization

### Modify Sensor Ranges
Edit the sensor generation function:
```python
# In generate_sensor_data() function
vibration = max(0, min(100, current['vibration'] + np.random.uniform(-10, 15)))
# Change the uniform range for different variance
```

### Adjust Alert Thresholds
Modify the thresholds in `analyze_sensors_and_generate_alerts()`:
```python
if sensors['vibration'] > 60:  # Change 60 to your desired threshold
    alerts.append(...)
```

### Change UI Colors
Customize the CSS in the `<style>` section:
```css
--primary: #1e3a8a;      /* Primary color */
--secondary: #dc2626;    /* Secondary color */
--warning: #f59e0b;      /* Warning color */
--success: #10b981;      /* Success color */
```

## 🚀 Production Deployment

To deploy this in production with real sensors:

### 1. **Hardware Integration**
```python
# Replace simulated data with real ESP32 sensor readings
def get_real_sensor_data():
    # Connect to MQTT broker or HTTP endpoint
    vibration = mqtt_client.read_topic('sensors/vibration')
    pressure = mqtt_client.read_topic('sensors/pressure')
    fuel_level = mqtt_client.read_topic('sensors/fuel')
    drilling_depth = mqtt_client.read_topic('sensors/depth')
    return {
        'vibration': vibration,
        'pressure': pressure,
        'fuel_level': fuel_level,
        'drilling_depth': drilling_depth
    }
```

### 2. **Database Integration**
```python
# Store data in database for persistence
import sqlite3

def save_sensor_reading(sensors):
    conn = sqlite3.connect('borewell_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO sensor_readings
        (timestamp, vibration, pressure, fuel_level, depth)
        VALUES (?, ?, ?, ?, ?)
    ''', (datetime.now(), sensors['vibration'], sensors['pressure'], 
          sensors['fuel_level'], sensors['drilling_depth']))
    conn.commit()
    conn.close()
```

### 3. **Cloud Deployment**
- Deploy to Streamlit Cloud: `streamlit run app.py`
- Use Docker for containerization
- Deploy on AWS EC2, Azure, or Google Cloud

### 4. **Real-Time Updates**
- Integrate WebSockets for live data streaming
- Use message queues (RabbitMQ, Kafka) for data flow
- Implement automatic data refresh intervals

## 📝 File Structure

```
smart-borewell-monitoring/
├── app.py                 # Main Streamlit application
├── README.md             # This file
└── requirements.txt      # Python dependencies (optional)
```

### requirements.txt (Optional)
```
streamlit==1.31.0
pandas==2.1.3
numpy==1.26.3
plotly==5.18.0
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution**: Install Streamlit
```bash
pip install streamlit
```

### Issue: Application runs but shows no data
**Solution**: Click "Generate Sensor Data" button to populate sensor readings

### Issue: Charts not displaying
**Solution**: Generate at least 2 sensor readings. Charts need historical data to display trends.

### Issue: Port already in use
**Solution**: Run on a different port
```bash
streamlit run app.py --server.port 8502
```

## 📞 Support & Contact

For issues, feature requests, or improvements, please contact:
- Engineering Team
- IoT Operations
- Data Analytics Team

## 📄 License

This project is proprietary software for borewell drilling operations.
All rights reserved.

## 🎯 Future Enhancements

- [ ] Real sensor hardware integration (ESP32/Arduino)
- [ ] Cloud database storage (PostgreSQL/MongoDB)
- [ ] Mobile app for field monitoring
- [ ] Machine learning-based anomaly detection
- [ ] Predictive maintenance scheduling
- [ ] Historical analytics and reporting
- [ ] Multi-rig dashboard for fleet management
- [ ] Alert notifications (Email/SMS/Push)
- [ ] Role-based access control
- [ ] Data export functionality

## 🏆 System Architecture

```
┌─────────────────────┐
│  Physical Sensors   │
│  (ESP32 + Sensors)  │
└──────────┬──────────┘
           │ MQTT/HTTP
┌──────────▼──────────┐
│  Cloud Server       │
│  (Data Collection)  │
└──────────┬──────────┘
           │ API/Database
┌──────────▼──────────┐
│  Streamlit App      │
│  (This Dashboard)   │
└─────────────────────┘
           │
┌──────────▼──────────┐
│  User Interface     │
│  (Web Browser)      │
└─────────────────────┘
```

---

**Version**: 1.0  
**Last Updated**: 2024  
**Status**: Production Ready
