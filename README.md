# 🛡️ AI Phishing Detector

An AI-powered phishing detection system that analyzes URLs and determines whether they are legitimate or potentially malicious. The project combines Machine Learning, SSL validation, domain age analysis, and AI-generated explanations to provide a comprehensive security assessment.

---

## 🚀 Features

### 🔍 URL Phishing Detection

* Detects phishing and legitimate URLs using a trained Machine Learning model.

### 🤖 AI Explanations

* Uses Google Gemini AI to explain why a URL is considered safe or suspicious.

### 🔒 SSL Certificate Validation

* Checks whether a website has a valid SSL certificate.
* Displays SSL issuer information.

### 📅 Domain Age Analysis

* Retrieves domain age information.
* Helps identify newly registered suspicious domains.

### ⚠️ Risk Assessment

* Classifies URLs into different risk levels:

  * Low Risk
  * Medium Risk
  * High Risk

### 🏢 Trusted Domain Verification

* Whitelists trusted domains such as:

  * Google
  * GitHub
  * YouTube
  * OpenAI
  * ChatGPT
  * Amazon
  * Microsoft
  * And more

### 📊 Scan History Dashboard

* Stores scan history in SQLite database.
* Displays previous scans and statistics.

### 🎨 Modern Cybersecurity UI

* Responsive design.
* Dark cybersecurity theme.
* Professional dashboard interface.

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* Scikit-Learn
* SQLite
* Google Gemini API

### Frontend

* HTML
* CSS
* JavaScript

### Machine Learning

* TF-IDF Vectorization
* URL Feature Extraction
* Classification Model

---

## 📂 Project Structure

```text
AI-Phishing-Detector/

├── backend/
│   ├── services/
│   ├── app.py
│   ├── database.py
│   ├── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── history.html
│   ├── style.css
│   ├── script.js
│   └── history.js
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Phishing-Detector.git
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 6. Run Backend

```bash
uvicorn app:app --reload
```

### 7. Open Frontend

Open:

```text
frontend/index.html
```

or run using Live Server.

---



## 🔮 Future Improvements

* VirusTotal Integration
* Google Safe Browsing Integration
* Export History as CSV
* Advanced Analytics Dashboard
* User Authentication
* Real-Time Threat Intelligence

---

## 👨‍💻 Author

**Pranjal Khinchi**

Cybersecurity & Advanced Computing Student

---

## ⭐ Support

If you found this project useful, consider giving it a star on GitHub.
