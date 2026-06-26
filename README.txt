================================================================
  MDDS — Malicious Domain Detection System
  MCA Final Year Project
================================================================

FOLDER STRUCTURE
----------------
MDDS_Project/
│
├── backend/
│   ├── features.py       ← Feature extraction (21 features)
│   ├── train.py          ← Train ML model
│   └── app.py            ← Flask REST API
│
├── frontend/
│   └── index.html        ← Web UI (open in browser)
│
├── data/
│   └── domains.csv       ← Generated training dataset
│
├── models/               ← Trained model files (auto-created)
│   ├── ensemble.pkl
│   ├── rf.pkl
│   ├── xgb.pkl
│   └── meta.pkl
│
├── generate_dataset.py   ← Creates training data
├── requirements.txt      ← Python packages list
│
├── SETUP_WINDOWS.bat     ← One-click setup (Windows)
├── setup_mac_linux.sh    ← One-click setup (Mac/Linux)
└── README.txt            ← This file


================================================================
  STEP-BY-STEP SETUP (READ THIS CAREFULLY)
================================================================

BEFORE YOU START
----------------
Make sure Python 3.9+ is installed.
Download: https://www.python.org/downloads/
During install — CHECK "Add Python to PATH" checkbox!

Verify Python is installed:
  Open Command Prompt → type:  python --version
  You should see something like: Python 3.11.x


----------------------------------------------------------------
  OPTION A: One-Click Setup (Recommended)
----------------------------------------------------------------

Windows:
  Double-click  SETUP_WINDOWS.bat
  Wait for all 3 steps to finish (~1 minute)

Mac / Linux:
  Open Terminal in this folder
  Run:   bash setup_mac_linux.sh


----------------------------------------------------------------
  OPTION B: Manual Setup (Step by Step)
----------------------------------------------------------------

Open Command Prompt / Terminal in the MDDS_Project folder.

Step 1 — Install packages:
  pip install -r requirements.txt

Step 2 — Generate dataset:
  python generate_dataset.py

Step 3 — Train model:
  python backend/train.py

  Expected output:
    Accuracy  : ~95%+
    ROC-AUC   : ~0.98


----------------------------------------------------------------
  RUNNING THE PROJECT
----------------------------------------------------------------

Step 4 — Start Flask API server:
  python backend/app.py

  You will see:
    MDDS API — http://localhost:5000
    Press Ctrl+C to stop

  KEEP THIS WINDOW OPEN!

Step 5 — Open the UI:
  Open the file:  frontend/index.html
  in Chrome / Firefox / Edge

  The green dot in the top-right confirms API is connected.
  If you see a red dot, make sure Step 4 is running.


================================================================
  API ENDPOINTS
================================================================

  POST  http://localhost:5000/api/scan
        Body: {"domain": "example.com"}

  POST  http://localhost:5000/api/scan/bulk
        Body: {"domains": ["a.com", "b.com", "c.com"]}

  GET   http://localhost:5000/api/stats
  GET   http://localhost:5000/api/history
  GET   http://localhost:5000/api/health


================================================================
  TEST DOMAINS
================================================================

SAFE (should score < 30):
  google.com, github.com, wikipedia.org, sbi.co.in, amazon.in

MALICIOUS (should score > 80):
  paypa1-secure-login.com   → Homoglyph Attack
  hdfc-kyc-update.tk        → Phishing
  arnazon-offers.net        → Typosquatting
  xkqzwtfdjvbp.com          → DGA Malware
  free-iphone15-winner.ml   → Social Engineering
  sbi-otp-verify.ml         → Phishing


================================================================
  TROUBLESHOOTING
================================================================

"pip is not recognized"
  → Python is not in PATH. Reinstall Python and check the
    "Add Python to PATH" box.

"ModuleNotFoundError: No module named 'flask'"
  → Run:  pip install -r requirements.txt

"Models not found" or red dot in UI
  → Run:  python backend/train.py  first

"Cannot reach API"
  → Make sure  python backend/app.py  is running in another
    terminal window. Keep it open.

"Port 5000 already in use"
  → Another app is using port 5000.
  → Edit backend/app.py, last line:  port=5000  → port=5001
  → Edit frontend/index.html, line:  const API = "http://localhost:5000"
    → change to port 5001

================================================================
  TECH STACK
================================================================

  Language   : Python 3.9+
  ML Models  : scikit-learn (Random Forest), XGBoost
  API        : Flask 3.0, flask-cors
  Features   : tldextract, NumPy, Pandas
  Frontend   : HTML5, CSS3, Vanilla JavaScript
  Models     : joblib serialisation

================================================================
