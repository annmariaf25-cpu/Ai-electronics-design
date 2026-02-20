# Quick Start Guide

## 🚀 Getting Started in 3 Easy Steps

### Step 1: Install Python (if not already installed)
- Download from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

### Step 2: Open Command Prompt and Navigate to Project Folder
```bash
cd "C:\Users\ANN MARIA\OneDrive\Desktop\yyyuuuu\AI-Project-Assistant"
```

### Step 3: Install Flask and Run
```bash
# Install Flask (only first time)
pip install Flask

# Run the application
python app.py
```

### Step 4: Open in Browser
Go to: http://127.0.0.1:5000

---

## 📋 Example Test Cases

### Test 1: Smart Irrigation System
1. Type: "Smart irrigation system"
2. Click "Analyze Project"
3. Expected: Shows 10 components, ₹4,700 total, 8 steps, 6 faults

### Test 2: Bluetooth Car (Partial Name)
1. Type: "Bluetooth car"
2. Click "Analyze Project"
3. Expected: Shows Bluetooth Controlled Car details

### Test 3: Weather Monitoring
1. Type: "Weather"
2. Click "Analyze Project"
3. Expected: Shows Weather Station details

### Test 4: Invalid Input
1. Type: "xyz"
2. Click "Analyze Project"
3. Expected: Shows "couldn't find project details" message

### Test 5: Using Quick Example Buttons
1. Click any example button (e.g., "Line Follower Robot")
2. Click "Analyze Project"
3. Expected: Instant project details

---

## 📊 Expected Output Format

```
PROJECT OVERVIEW
Project: Smart Irrigation System
Type: IoT

COMPONENTS (10 items)
| Component Name | Purpose | Unit Cost | Qty | Total |
|---|---|---|---|---|
| Arduino Microcontroller | Main controller | ₹500 | 1 | ₹500 |
| Soil Moisture Sensor | Detect soil moisture | ₹150 | 1 | ₹150 |
| ... | ... | ... | ... | ... |

TOTAL COST: ₹4,700

PROCEDURE (8 steps)
1. Gather all components and verify their working condition
2. Connect soil moisture sensor to Arduino analog pin A0
3. ... (8 total steps)

COMMON FAULTS (6 items)
⚠️ Power supply insufficient - pump draws high current...
⚠️ Missing relay module - Arduino cannot directly handle...
... (6 total faults)
```

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError: No module named 'flask'" | Run: `pip install Flask` |
| "Address already in use" | Change port in app.py: `app.run(port=5001)` |
| "Page can't be reached" | Check if Flask is running in terminal |
| "404 Not Found" | Make sure you're using http://127.0.0.1:5000 |
| "JavaScript errors in console" | Refresh page (Ctrl+F5) |

---

## 🎯 What Each File Does

| File | Purpose | Lines |
|------|---------|-------|
| app.py | Flask backend, project database, API routes | 320 |
| templates/index.html | Frontend HTML structure | 110 |
| static/style.css | Styling and responsive design | 500 |
| static/script.js | JavaScript for interactivity | 140 |
| requirements.txt | Python dependencies | 2 |

---

## ✅ Verification Checklist

After running the app, verify:
- [ ] Flask server starts without errors
- [ ] Terminal shows "Running on http://127.0.0.1:5000"
- [ ] Browser page loads with purple gradient header
- [ ] Input field is visible and clickable
- [ ] Example project buttons are displayed
- [ ] Can type in project name
- [ ] "Analyze Project" button responds to click
- [ ] Results display with components table
- [ ] All cost calculations are correct
- [ ] Procedure list shows 6-8 steps
- [ ] Fault warnings are displayed
- [ ] "Analyze Another Project" button works

---

## 🔍 Supported Projects (Type to Search)

Search by full name or keyword:

✅ **Smart irrigation system** - IoT water management
✅ **Bluetooth controlled car** - Robotics wireless control  
✅ **Weather station** - IoT environmental monitoring
✅ **Face recognition door lock** - IoT biometric security
✅ **Line follower robot** - Robotics autonomous movement
✅ **Motion sensor security system** - IoT alarm system
✅ **Temperature controlled fan** - IoT smart cooling

Try partial matches too: "irrigation", "car", "weather", "face", "line", "motion", "fan"

---

## 💾 File Sizes

- app.py: ~12 KB
- index.html: ~4 KB
- style.css: ~18 KB
- script.js: ~5 KB
- **Total: ~39 KB** (very lightweight!)

---

## 🎓 Learning Points

This project teaches:
- Python Flask web development
- REST API design (POST /analyze)
- Frontend-Backend communication
- JSON data exchange
- Responsive CSS design
- JavaScript DOM manipulation
- Project management basics

---

**Ready to start? Run: `python app.py`**
