# Gemini Resume ATS Scanner

A **Python + Streamlit web application** powered by **Google Gemini API** that helps users optimize their resumes for Applicant Tracking Systems (ATS).  

Upload your **resume (PDF)** and a **job description**, and the app will:  
- Highlight **missing keywords & skills**  
- Calculate **ATS match percentage**  
- Provide **strengths, weaknesses, and suggestions**  

This tool is designed to make resumes **job-ready** and improve chances of passing ATS filters.  

---

## 🛠️ Installation & Setup

### 1. Install Dependencies
Update and install required system packages:
```bash
sudo apt update && sudo apt install python3 python3-pip python3-venv -y
sudo apt install git -y
sudo apt install poppler-utils -y   # Required for PDF/image processing
```

---

Setup Virtual Environment
```
python3 -m venv venv
source venv/bin/activate
```
Install Python Packages
```
pip install --upgrade pip
pip install -r requirements.txt
```
Setup Google Gemini API Key
- Create a .streamlit folder and add your Gemini API key in secrets.toml:
```
mkdir -p .streamlit
nano .streamlit/secrets.toml
```
Add the following:
```
GOOGLE_API_KEY = "<your_api_key_here>"
```

---

Test Your API Key (Optionat)
- If you face API errors (like invalid API key), use the included test.py script to verify your key:
- Open test.py and replace the placeholder with your API key:
  ```
  GOOGLE_API_KEY = "<your_api_key_here>"
  ```
- Run the test script:
  ```
  python3 test.py
  ```
- If the script runs successfully, your API key is valid and ready to use.

---

Run the Application
- Run the app (default port 8501):
```
streamlit run app.py
```
Run on a specific port with no CORS issues:
```
streamlit run app.py --server.port 8501 --server.enableCORS false
```
# Usage
- Open the app in your browser: http://localhost:8501
- Enter/paste the job description.
- Upload your resume in PDF format.
- Click on action buttons to analyze:
  - Tell me about the Resume → Get evaluation of strengths & weaknesses.
  - Get Keywords → Extract key skills and keywords.
  - Percentage Match → Get match % + missing keywords + final thoughts.

---

Technologies Used
- Python
- Streamlit
- pdf2image
- Google Gemini API

