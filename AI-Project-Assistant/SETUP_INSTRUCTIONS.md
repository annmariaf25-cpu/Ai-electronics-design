# SETUP INSTRUCTIONS - Electronics AI Assistant

## Prerequisites

- **Python 3.9+** (Download from https://www.python.org/downloads/)
- **Git** (for version control)
- **Hugging Face API Key** (Free from https://huggingface.co/settings/tokens)

---

## LOCAL SETUP (Windows/Mac/Linux)

### Step 1: Clone or Download Project

```bash
git clone <your-repo-url>
cd AI-Project-Assistant
```

Or download and extract the ZIP file.

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask 2.3.3 - Web framework
- Requests 2.31.0 - HTTP library
- python-dotenv 1.0.0 - Environment variables
- gunicorn 21.2.0 - Production server

### Step 4: Set Up Environment Variables

**Option A: Using .env file (Recommended)**

1. Create a `.env` file in the project root:

```
HUGGINGFACE_API_KEY=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
FLASK_ENV=development
```

2. Get your API key:
   - Go to https://huggingface.co/settings/tokens
   - Click "New token"
   - Name it "AI-Assistant"
   - Select "Read" permissions
   - Copy the token

3. Paste the token into `.env` file

**Option B: Using environment variables directly**

```bash
# Windows (PowerShell)
$env:HUGGINGFACE_API_KEY="hf_your_token_here"

# Mac/Linux
export HUGGINGFACE_API_KEY="hf_your_token_here"
```

### Step 5: Test Installation

```bash
python services/huggingface_service.py
```

You should see:
```
Testing Hugging Face Service...
[AI] Analyzing: 'robot' via Mistral-7B...
[AI] ✅ Analysis complete
```

### Step 6: Run Locally

```bash
python app.py
```

Output:
```
========================================================
ELECTRONIC SYSTEM ARCHITECTURE — Industrial Design Platform
========================================================

Starting Flask server...
Open your browser and go to: http://127.0.0.1:5000

Available projects:
  1. Smart Irrigation System
  2. Bluetooth Controlled Car
  3. Weather Station
  ...
========================================================
```

**Open your browser and navigate to:**
```
http://127.0.0.1:5000
```

---

## TROUBLESHOOTING LOCAL SETUP

### Issue: "Python not found"
**Solution:** 
- Ensure Python is installed: `python --version`
- On Mac, use `python3` instead of `python`

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
# Activate virtual environment first
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Then install again
pip install -r requirements.txt
```

### Issue: "HUGGINGFACE_API_KEY not set"
**Solution:**
- Create `.env` file in project root
- Add: `HUGGINGFACE_API_KEY=hf_your_token_here`
- Save and restart the app

### Issue: "Port 5000 already in use"
**Solution:**
Edit `app.py` and change:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Use 5001 instead
```

### Issue: "Connection timeout when analyzing project"
**Solution:**
- Check internet connection
- Ensure your Hugging Face token is valid
- Try again - the AI model might be loading

---

## PRODUCTION DEPLOYMENT (Render.com)

### Step 1: Push to GitHub

```bash
git add .
git commit -m "Electronics AI Assistant - Production Ready"
git push origin main
```

### Step 2: Connect to Render

1. Go to https://render.com (Sign up free with GitHub)
2. Click "New +" → "Web Service"
3. Click "Connect GitHub repo"
4. Search for your repository
5. Click "Connect"

### Step 3: Configure Service

**Name:** `electronics-ai-assistant`

**Environment:** Python 3

**Build Command:**
```
pip install -r requirements.txt
```

**Start Command:**
```
gunicorn app:app
```

**Environment Variables:**

Add `HUGGINGFACE_API_KEY`:
1. Click "Add Environment Variable"
2. Key: `HUGGINGFACE_API_KEY`
3. Value: `hf_your_token_here` (paste your actual token)
4. Click "Add"

Add `FLASK_ENV`:
1. Click "Add Environment Variable"
2. Key: `FLASK_ENV`
3. Value: `production`
4. Click "Add"

### Step 4: Deploy

Click **"Create Web Service"**

Render will:
1. Build your application (~3-5 minutes)
2. Start the server
3. Provide a live URL

### Step 5: Your Live URL

Once deployed, your site is live at:
```
https://electronics-ai-assistant.onrender.com
```

(Render generates a unique URL - you can customize it in settings)

---

## PRODUCTION CHECKLIST

- [ ] Git repository created and pushed
- [ ] `.env.example` file provided with instructions
- [ ] `requirements.txt` updated with all dependencies
- [ ] `Procfile` configured for production
- [ ] `render.yaml` configured (optional, for yaml-based setup)
- [ ] Hugging Face API key obtained
- [ ] GitHub account connected to Render
- [ ] Environment variables set in Render dashboard
- [ ] Deployment triggered and successful
- [ ] Live URL working (tested in browser)
- [ ] Tested with "robot" input - got all 7 sections
- [ ] Tested with "sensor" input - got instant response
- [ ] Error handling tested (disconnect internet, use invalid input)

---

## FILE STRUCTURE

```
AI-Project-Assistant/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Render deployment config
├── render.yaml           # Render YAML config
├── .env.example          # Example environment variables
├── services/
│   ├── huggingface_service.py   # AI integration
│   └── __init__.py
├── templates/
│   └── index.html        # Frontend UI
├── static/
│   ├── style.css         # Styling
│   └── script.js         # JavaScript (frontend logic)
└── README.md             # Project documentation
```

---

## MONITORING & LOGS

**Local Development:**
```bash
# With debug output
FLASK_ENV=development python app.py

# With logging
python app.py 2>&1 | tee app.log
```

**Production (Render):**
1. Go to your service dashboard
2. Click "Logs" tab
3. View real-time server logs
4. Check for errors and performance

---

## UPDATING & MAINTENANCE

**To update dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

**To redeploy on Render:**
```bash
git push origin main
```

Render automatically rebuilds and redeployes on every push.

---

## SUPPORT & CONTACT

For issues or questions:
1. Check the troubleshooting section above
2. Review app.py comments and docstrings
3. Check Hugging Face documentation: https://huggingface.co/docs/api-inference

---

## LICENSE & CREDITS

Electronics AI Assistant
- Built with Flask, Hugging Face AI, and modern web technologies
- Free to use, modify, and deploy
- Powered by Mistral-7B model

---

**Deployment Date:** February 2026
**Last Updated:** February 20, 2026
**Status:** ✅ Production Ready
