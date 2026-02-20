# INSTALLATION & SETUP GUIDE

## 🎯 Quick Installation (3 Minutes)

### Prerequisites
- Windows 7 or higher
- Python 3.7 or higher (Download from https://www.python.org/downloads/)

### Step 1: Verify Python Installation
Open Command Prompt and run:
```
python --version
```
You should see: `Python 3.x.x`

If not, download and install Python from https://www.python.org/downloads/
**IMPORTANT:** Check "Add Python to PATH" during installation

### Step 2: Open Project Folder
Open Command Prompt and navigate to:
```
cd "C:\Users\ANN MARIA\OneDrive\Desktop\yyyuuuu\AI-Project-Assistant"
```

### Step 3: Install Dependencies
Run this command **only the first time**:
```
pip install -r requirements.txt
```

This will install Flask automatically.

### Step 4: Run the Application
```
python app.py
```

You should see:
```
======================================================
AI-Based Project Design Assistant
======================================================

Starting Flask server...
Open your browser and go to: http://127.0.0.1:5000

Available projects:
  1. Smart Irrigation System
  2. Bluetooth Controlled Car
  3. Weather Station
  4. Face Recognition Door Lock
  5. Line Follower Robot
  6. Motion Sensor Security System
  7. Temperature Controlled Fan

Running on http://127.0.0.1:5000
```

### Step 5: Open in Browser
1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to: `http://127.0.0.1:5000`
3. You should see the application homepage

---

## 🚀 FASTER WAY: Using Startup Scripts

### Windows Users (Easiest):
1. Navigate to: `C:\Users\ANN MARIA\OneDrive\Desktop\yyyuuuu\AI-Project-Assistant`
2. Double-click: `run.bat`
3. A Command Prompt will open and start the server
4. Open your browser to: `http://127.0.0.1:5000`

### Using Python Startup Script:
1. Open Command Prompt
2. Run: `python run.py`
3. The script will auto-install dependencies
4. Open your browser to: `http://127.0.0.1:5000`

---

## 📂 FILE STRUCTURE EXPLANATION

```
AI-Project-Assistant/                 (Main folder)
│
├── app.py                            # Flask backend (main file)
├── run.bat                           # Windows startup script
├── run.py                            # Python startup script
├── requirements.txt                  # Dependencies list
├── README.md                         # Full documentation
├── QUICKSTART.md                     # Quick reference
├── DELIVERY_SUMMARY.md               # This project summary
│
├── templates/                        # Flask template folder
│   └── index.html                    # Web page HTML
│
└── static/                           # Static files folder
    ├── style.css                     # Styling
    └── script.js                     # JavaScript code
```

**Key Points:**
- `app.py` contains all project data (7 projects, 70 components, 56 steps, 42 faults)
- `templates/index.html` is the webpage structure
- `static/style.css` is the styling (works on desktop, tablet, mobile)
- `static/script.js` handles user interactions
- No database needed - everything is in Python code

---

## ✅ VERIFICATION STEPS

After opening http://127.0.0.1:5000, verify:

### 1. Page loads correctly
- [ ] Purple gradient header visible
- [ ] Title reads "AI Project Design Assistant"
- [ ] Subtitle visible

### 2. Input section works
- [ ] Text input field is visible
- [ ] "Analyze Project" button is visible and clickable
- [ ] Example project buttons are displayed below

### 3. Test with an example project
- [ ] Click on any example button (e.g., "Smart Irrigation System")
- [ ] Click "Analyze Project" button
- [ ] Wait for results (you'll see a loading spinner)

### 4. Results display correctly
- [ ] Project name appears
- [ ] Project type appears
- [ ] Components table displays with columns: Name, Purpose, Cost, Qty, Total
- [ ] Total cost is shown at bottom (in INR currency)
- [ ] Procedure steps are numbered 1-8
- [ ] Common faults are listed with warning icons
- [ ] "Analyze Another Project" button appears at bottom

---

## 🔧 TROUBLESHOOTING

### Problem: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Run this command:
```
pip install Flask
```

### Problem: "Address already in use" or "Port 5000 already in use"
**Solution:** Someone else is using port 5000
```
# Try a different port by editing app.py
# Change the last line from:
app.run(debug=True, host='127.0.0.1', port=5000)
# To:
app.run(debug=True, host='127.0.0.1', port=5001)
```

### Problem: "Page can't be reached" or "Connection refused"
**Solution:** 
1. Check if Flask is running in Command Prompt (you should see "Running on..." message)
2. Make sure you're using the correct URL: http://127.0.0.1:5000
3. Try refreshing the page (Ctrl+F5)

### Problem: Blank page or no styling
**Solution:**
1. Refresh the page (Ctrl+F5)
2. Check browser console for errors (Press F12, click Console tab)
3. Try a different browser

### Problem: Input field doesn't work
**Solution:**
1. Check browser console (F12) for JavaScript errors
2. Make sure JavaScript is enabled
3. Try typing and pressing Enter instead of clicking button

### Problem: Results don't show after clicking "Analyze"
**Solution:**
1. Check if you typed at least 3 characters
2. Check browser console for errors (F12)
3. Try with a different project name (e.g., "Smart irrigation system")

---

## 🎓 TESTING THE APPLICATION

### Test Case 1: Smart Irrigation System
**Input:** Smart irrigation system
**Expected Output:**
- Project: Smart Irrigation System
- Type: IoT
- Components: 10 items
- Total Cost: INR 3,600
- Steps: 8
- Faults: 6

### Test Case 2: Partial Search (Bluetooth Car)
**Input:** Bluetooth car
**Expected Output:**
- Project: Bluetooth Controlled Car
- Type: Robotics
- Components: 10 items
- Total Cost: INR 3,780

### Test Case 3: Weather Search
**Input:** Weather
**Expected Output:**
- Project: Weather Station
- Type: IoT
- Components: 10 items
- Total Cost: INR 3,500

### Test Case 4: Invalid Project
**Input:** xyz invalid project
**Expected Output:**
- Error message: "Sorry! I couldn't find project details for 'xyz invalid project'..."

---

## 📊 PROJECT DATA SUMMARY

The application comes pre-loaded with 7 projects:

| # | Project Name | Type | Cost | Components |
|---|---|---|---|---|
| 1 | Smart Irrigation System | IoT | INR 3,600 | 10 |
| 2 | Bluetooth Controlled Car | Robotics | INR 3,780 | 10 |
| 3 | Weather Station | IoT | INR 3,500 | 10 |
| 4 | Face Recognition Door Lock | IoT | INR 11,130 | 10 |
| 5 | Line Follower Robot | Robotics | INR 2,830 | 10 |
| 6 | Motion Sensor Security System | IoT | INR 1,850 | 10 |
| 7 | Temperature Controlled Fan | IoT | INR 2,050 | 10 |

**Each project includes:**
- 10 electronic components with costs
- 8 step-by-step procedure
- 6 common mistakes/faults
- Total cost calculation

---

## 🌐 ACCESSING THE APPLICATION

### From Same Computer:
- http://127.0.0.1:5000
- http://localhost:5000

### From Different Computer on Same Network:
1. Get your IP address:
   - Open Command Prompt
   - Run: `ipconfig`
   - Find "IPv4 Address" (e.g., 192.168.1.100)
2. Access from other computer:
   - http://192.168.1.100:5000

---

## 💡 TIPS FOR BEST EXPERIENCE

1. **Use Modern Browser**
   - Chrome, Firefox, Edge, or Safari
   - Internet Explorer is NOT supported

2. **JavaScript Required**
   - Make sure JavaScript is enabled
   - If disabled, enable it in browser settings

3. **Full Screen Mode**
   - Press F11 for full-screen browsing
   - Press F11 again to exit

4. **On Mobile Devices**
   - The app is fully responsive
   - Works on iPhone, Android, tablets
   - Easier to read in landscape mode

5. **Copy Results**
   - Select text and copy (Ctrl+C)
   - Share with others via email or messaging

---

## 🔐 SECURITY NOTE

- This application runs locally on your computer
- No data is sent to any server
- No internet connection required
- Your data is safe and private
- No cookies or tracking

---

## 📞 NEED HELP?

### Check Documentation:
1. **README.md** - Full project documentation
2. **QUICKSTART.md** - Quick reference guide
3. **DELIVERY_SUMMARY.md** - Project summary
4. **This file** - Detailed setup guide

### Debug Steps:
1. Check terminal/Command Prompt output
2. Check browser console (F12 → Console tab)
3. Verify all files are in correct folders
4. Reinstall Flask: `pip install --upgrade Flask`

---

## 🎉 YOU'RE ALL SET!

The application is ready to use. Follow these steps:

1. **Install Python** (if not already installed)
2. **Navigate to project folder**
3. **Run: `python app.py`** or double-click `run.bat`
4. **Open: `http://127.0.0.1:5000`** in your browser
5. **Start analyzing projects!**

Enjoy learning about electronics and robotics projects! 🚀

---

**Questions? Check the README.md file for complete documentation.**
