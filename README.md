# 🚀 CareerPath AI

## Intelligent Career Guidance & AI Resume Analysis System

CareerPath AI is a full-stack web application developed to help **Students, Freshers, and Working Professionals** discover suitable career paths based on their skills and improve their resumes using AI-powered analysis.

This project combines **Skill-Based Career Recommendation**, **AI Resume Analysis**, **RFID Authentication**, **Interactive Dashboards**, and **PDF Report Generation** into a single platform.

> 🎓 Individual Final Year Project | Built with Python, Streamlit, PostgreSQL & AI

---

## 🌐 Live Demo

🔗 **Application:** https://career2026.streamlit.app/

---

# 🔑 Demo Credentials

## 👨‍🎓 Student Login

```text
Username : rohit
Password : Rg123456
```

## 👨‍💼 Admin Login

```text
Username : admin
Password : admin123
```

> These credentials are provided only for demonstration purposes.

---

# ✨ Features

## 🔐 Authentication

- Username & Password Login
- RFID Card Login
- Password Hashing
- Secure Authentication
- Separate Admin Login

---

## 🎯 Career Recommendation System

- Skill-Based Career Matching
- Top 6 Career Recommendations
- Match Score Calculation
- Required Skills
- Missing Skills
- Salary Information
- Learning Resources
- Career Description

---

## 🤖 AI Resume Analyzer

- Upload Resume (PDF)
- Paste Job Description
- Resume Parsing
- TF-IDF Vectorization
- Cosine Similarity
- Groq AI Integration
- ATS-style Resume Analysis
- Skill Match
- Strengths
- Weaknesses
- Missing Skills
- Personalized Suggestions
- Download PDF Report

---

## 📊 Interactive Dashboard

- Plotly Charts
- Career Overview
- Career Comparison
- Interactive Visualizations

---

## 👨‍💼 Admin Panel

- Add Student
- Update Student
- Delete Student
- Activate User
- Deactivate User
- Assign RFID Card
- Reassign RFID Card
- Student Management
- Login Logs

---

## 📄 PDF Reports

Generate downloadable PDF reports for:

- Career Recommendation Report
- Resume Analysis Report

---

# 🛠 Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### Database

- PostgreSQL

### Machine Learning

- Scikit-learn
- TF-IDF
- Cosine Similarity

### Artificial Intelligence

- Groq API
- Google Generative AI

### Data Visualization

- Plotly

### Python Libraries

- Pandas
- pdfplumber
- PyPDF2
- ReportLab
- psycopg2-binary
- python-dotenv
- PySerial

### Hardware

- Arduino Uno
- RC522 RFID Reader

---

# ⚙️ Career Recommendation Workflow

1. User selects skills.
2. Skills are compared with the PostgreSQL database.
3. Match score is calculated using the following formula:

```text
(Matched Skills / Required Skills) × 100
```

4. The system recommends the Top 6 matching careers.

---

# 🤖 Resume Analyzer Workflow

```text
Upload Resume (PDF)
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

- Password Hashing
- RFID Authentication
- Secure Login System
- Separate User & Admin Access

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

Add screenshots here:

- Login Page
- RFID Authentication
- Admin Dashboard
- Student Management
- Career Recommendation
- Career Overview
- Resume Analyzer
- Resume Result

---

# 🚀 Future Enhancements

- Interview Preparation Module
- Job Recommendation API
- Email Notifications
- Resume Version Comparison
- Cloud Database
- Multi-language Support
- Advanced Analytics Dashboard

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

## 📬 Feedback

Suggestions and feedback are always welcome.

Thank you for visiting **CareerPath AI** ❤️
