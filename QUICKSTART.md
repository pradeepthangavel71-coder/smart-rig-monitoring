# ⚡ Quick Start Guide - Smart Borewell Rig Monitoring System

Get up and running in 2 minutes!

## 🚀 Quick Setup

### Step 1: Install Python (if not already installed)
- Download Python 3.8+ from https://www.python.org
- Install it on your system

### Step 2: Install Dependencies (Choose One)

**Option A: Using requirements.txt (Recommended)**
```bash
pip install -r requirements.txt
```

**Option B: Manual Installation**
```bash
pip install streamlit pandas numpy plotly
```

### Step 3: Run the Application
```bash
streamlit run app.py
```

✅ The dashboard will open in your browser at `http://localhost:8501`

---

## 📊 First Steps

1. **See the Dashboard**: The app loads with default sensor values
2. **Generate Data**: Click **"🔄 Generate Sensor Data"** button
3. **Watch Data Update**: Sensor values change in real-time
4. **Check Alerts**: AI automatically detects anomalies
5. **View Trends**: Click the button multiple times to build trend charts

---

## 🎯 What to Try

### 1. Generate Multiple Data Points
- Click "Generate Sensor Data" 10+ times
- This builds historical trends for charts

### 2. Observe the Health Score
- Changes based on sensor conditions
- Goes from Green (90+) → Yellow (60-80) → Red (<50)

### 3. Trigger Alerts
- Keep clicking "Generate Sensor Data"
- Watch how vibration and pressure randomly spike
- See AI alerts trigger automatically

### 4. Check the Data Table
- Scroll down to see all sensor readings
- Each row is a timestamped measurement

---

## 📈 Dashboard Sections Explained

### Top Section: Rig Info
- **Rig Name**: Identification
- **Current Depth**: How deep the drill has gone
- **Machine Status**: 🟢 Green (good) / 🟡 Yellow (warning) / 🔴 Red (critical)

### Sensor Cards
Four colorful boxes showing:
1. **Vibration** - Should stay below 45%
2. **Pressure** - Should stay below 250 bar
3. **Fuel** - Should stay above 25%
4. **Depth** - Increases as drilling progresses

### Health Score
Large circular number (0-100):
- 90-100 = ✅ Excellent
- 70-89 = 🟢 Good
- 50-69 = 🟡 Fair
- <50 = 🔴 Critical

### Alerts Section
Red/Yellow boxes with warnings:
- 🔴 Red alerts = Immediate action needed
- 🟡 Yellow alerts = Monitor closely

### Charts (After Generating Data)
Four line graphs showing trends:
1. Vibration over time
2. Pressure over time
3. Fuel consumption
4. Drilling depth progress

### Data Table
Complete list of all measurements with timestamps

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "streamlit not found" | Run: `pip install streamlit` |
| No charts showing | Generate data 2+ times (charts need history) |
| Dashboard won't load | Make sure you're in the correct directory with `app.py` |
| Port 8501 in use | Run: `streamlit run app.py --server.port 8502` |

---

## 💡 Tips & Tricks

✅ **Tip 1**: Generate data multiple times in succession to create bigger changes in sensor values

✅ **Tip 2**: Watch the Health Score change as you generate different data points

✅ **Tip 3**: Observe which alerts trigger based on sensor thresholds

✅ **Tip 4**: The charts are interactive - hover to see exact values, click legend items to hide/show lines

✅ **Tip 5**: Try resizing your browser window - dashboard is fully responsive

---

## 🎓 Understanding the Data

### When Vibration Increases
- Simulates drill bit hitting harder rock
- Can indicate tool wear or improper drilling

### When Pressure Spikes
- Simulates resistance in the drilling process
- High pressure = more force needed to drill

### When Fuel Decreases
- Simulates fuel consumption during drilling
- Rapid drops indicate potential leakage

### When Depth Increases
- Shows drilling progress
- Combined with low vibration = efficient drilling

---

## 📱 Useful Shortcuts

- **F11**: Fullscreen browser (better for dashboard)
- **Ctrl/Cmd + Scroll**: Zoom in/out
- **Ctrl/Cmd + R**: Refresh the page

---

## 🚀 Next Steps

After getting comfortable with the demo:

1. **Explore Settings**: Check the CSS styling in the code
2. **Modify Thresholds**: Change alert levels in the code
3. **Add More Sensors**: Extend with new sensor types
4. **Connect Real Hardware**: Replace `generate_sensor_data()` with real ESP32 data
5. **Add Database**: Store data permanently in SQLite or PostgreSQL

---

## 📞 Need Help?

Check the full **README.md** for detailed documentation on:
- AI Alert Logic
- Production Deployment
- Database Integration
- Hardware Setup

---

**Enjoy your Smart Borewell Monitoring Dashboard! 🎉**
