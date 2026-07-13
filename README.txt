# 🚀 CareerPath AI

### Intelligent Career Guidance & AI Resume Analysis System

CareerPath AI is a full-stack intelligent web application that helps **Students, Freshers, and Working Professionals** discover the most suitable career path based on their skills and improve their resumes using AI-powered analysis.

Unlike traditional career guidance platforms, CareerPath AI combines **Skill-Based Career Recommendation**, **AI Resume Analysis**, **RFID Authentication**, **Interactive Dashboards**, and **PDF Report Generation** into a single modern application.

> 🎓 Individual Final Year Project | Built with Python, Streamlit, PostgreSQL & AI

---

# 🌐 Live Demo

🔗 **Application:** https://career2026.streamlit.app/

### Demo Credentials

#### 👨‍🎓 Student Login

```
Username : rohit
Password : Rg123456
```

#### 👨‍💼 Admin Login

```
Username : admin
Password : admin123
```

> These demo credentials are provided only for testing the application.

---

# ✨ Features

## 🔐 Secure Authentication

* Username & Password Login
* RFID Card Login
* Separate Admin Login
* Password Hashing
* Secure Authentication Flow

---

## 🎯 Career Recommendation System

Select your skills and receive personalized career recommendations.

Features include:

* Top 6 Career Recommendations
* Match Score Calculation
* Required Skills
* Missing Skills
* Salary Information
* Learning Resources
* Career Description

---

## 🤖 AI Resume Analyzer

Improve your resume before applying for jobs.

Features:

* Upload Resume (PDF)
* Paste Job Description
* Resume Parsing
* TF-IDF Vectorization
* Cosine Similarity
* AI Feedback using Groq API
* ATS-style Resume Analysis
* Skill Match
* Strengths & Weaknesses
* Missing Skills
* Personalized Recommendations
* PDF Report Download

---

## 📊 Interactive Dashboard

Visualize career insights using interactive charts.

* Plotly Visualizations
* Career Overview
* Career Comparison
* Interactive Analytics

---

## 👨‍💼 Admin Panel

Complete student management system.

* Add Student
* Update Student
* Delete Student
* Activate / Deactivate Users
* Assign RFID Cards
* Reassign RFID Cards
* Student Management
* Login Logs

---

## 📄 PDF Reports

Generate professional reports for

* Career Recommendation
* Resume Analysis

---

# 🛠 Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Database

* PostgreSQL

### Artificial Intelligence

* Groq API
* Google Generative AI

### Machine Learning

* Scikit-learn
* TF-IDF
* Cosine Similarity

### Data Visualization

* Plotly

### Python Libraries

* Pandas
* pdfplumber
* PyPDF2
* ReportLab
* psycopg2-binary
* python-dotenv
* PySerial

### Hardware

* Arduino Uno
* RC522 RFID Reader

---

# ⚙️ How Career Recommendation Works

1. User selects their skills.
2. Skills are matched with career data stored in PostgreSQL.
3. Match Score is calculated.

**Formula**

```
(Matched Skills / Required Skills) × 100
```

4. Top 6 matching careers are displayed.

---

# 🤖 How Resume Analyzer Works

```
Upload Resume
        │
        ▼
Extract Resume Text
        │
        ▼
Paste Job Description
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Cosine Similarity
        │
        ▼
Groq AI Analysis
        │
        ▼
ATS Report Generation
        │
        ▼
Download PDF Report
```

---

# 🔒 Security

* Password Hashing
* Secure Authentication
* RFID-based Login
* Separate User & Admin Access

---

# 🚀 Installation

```bash
git clone https://github.com/Rohit079777/career.git

cd career

pip install -r requirements.txt

streamlit run app.py
```

---

# 📸 Screenshots

> Add screenshots of the following pages:

* Login Page
* Admin Dashboard
* Student Management
* Career Recommendation
* Career Overview
* Resume Analyzer
* Resume Analysis Result
* RFID Authentication

---

# 🚀 Future Enhancements

* Interview Preparation Module
* Real-time Job Recommendations
* Email Notifications
* Resume Version Comparison
* Cloud Database Support
* Multi-language Support
* Advanced Analytics Dashboard

---

# 👨‍💻 Developer

**Rohit Gupta**

Bachelor of Computer Applications (BCA)

Individual Final Year Project

---

# ⭐ Support

If you found this project useful,

⭐ Star this repository

🍴 Fork the repository

💬 Share your feedback

Every star motivates me to build more real-world projects.

---

## Thank you for visiting CareerPath AI ❤️
