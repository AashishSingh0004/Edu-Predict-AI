# Edu-Predict-AI
AI-powered student performance analysis and dropout prediction system using Machine Learning, Random Forest, Flask, and Oracle APEX.

# 🎓 EduPredict AI – Student Performance & Dropout Prediction System

## 📌 Project Overview

**EduPredict AI** is an AI-powered Student Performance Analysis and Dropout Prediction System designed to identify students who may be at academic risk.

The system uses Machine Learning algorithms, particularly the **Random Forest Classifier**, to analyze academic information such as attendance, marks, and other student-related factors to predict student performance and potential dropout risks.

The main objective is to help educational institutions identify academically weak students at an early stage and take appropriate actions to improve their academic performance.

## 🎯 Objectives

- Predict student academic performance using Machine Learning.
- Identify students who are at risk of dropping out.
- Analyze attendance and academic records.
- Provide data-driven insights for faculty and administrators.
- Support early intervention and improve student retention.
- Develop a centralized student performance management system.

## 🚀 Key Features

- **Student Management:** Store and manage student information.
- **Attendance Analysis:** Monitor student attendance and calculate attendance percentages.
- **Performance Analysis:** Analyze students' academic marks and records.
- **Dropout Prediction:** Predict students who may be at risk using a trained ML model.
- **Machine Learning Integration:** Random Forest classification model.
- **Prediction API:** Flask-based backend for processing prediction requests.
- **Database Management:** Oracle database integration.
- **Dashboard:** Display student information and prediction results through Oracle APEX.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and Machine Learning |
| Pandas | Data preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Prediction model |
| Flask | REST API development |
| Oracle Database | Data storage |
| Oracle APEX | Application frontend |
| Joblib | Saving and loading ML models |
| HTML, CSS, JavaScript | Frontend technologies |

## 🤖 Machine Learning Model

The project uses a **Random Forest Classifier** to predict student academic risk.

### Model Workflow

1. Collect student academic datasets.
2. Clean and preprocess the data.
3. Select relevant features.
4. Split the dataset into training and testing sets.
5. Train the Random Forest model.
6. Evaluate model performance.
7. Save the trained model using Joblib.
8. Integrate the model with Flask API.
9. Generate predictions using student input data.

## 🏗️ System Architecture

```text
        STUDENT DATA
              |
              v
      ORACLE DATABASE
              |
              v
       ORACLE APEX
              |
              v
         FLASK API
              |
              v
     RANDOM FOREST MODEL
              |
              v
      PREDICTION RESULTS
              |
              v
       APEX DASHBOARD
```

## 📂 Project Structure

```text
EduPredict-AI/
│
├── backend/
│   ├── app.py
│   ├── predict.py
│   ├── models/
│   │   └── edupredict_model.pkl
│   └── requirements.txt
│
├── dataset/
│   └── student_dropout.csv
│
├── frontend/
│   └── Oracle APEX Application
│
├── README.md
└── .gitignore
```

*Note: Adjust the folder structure according to your actual repository.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/EduPredict-AI.git
```

### 2. Navigate to the Project

```bash
cd EduPredict-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 6. Run Flask Application

```bash
python backend/app.py
```

The Flask backend will start on the configured local development address.

## 📊 Expected Outcomes

- Early identification of academically weak students.
- Prediction of potential dropout risks.
- Better monitoring of student attendance.
- Improved academic planning and decision-making.
- Data-driven support for educational institutions.

## 🔮 Future Enhancements

- Integration of additional Machine Learning algorithms.
- Advanced student analytics and visualization.
- Automated notifications for at-risk students.
- Student progress tracking.
- Improved prediction accuracy through model optimization.
- Mobile-friendly application interface.

## 👨‍💻 Project Information

**Project Name:** EduPredict AI

**Domain:** Artificial Intelligence & Machine Learning

**Project Type:** Academic / Minor Project

**Machine Learning Algorithm:** Random Forest Classifier

**Backend:** Python Flask

**Database:** Oracle Database

**Frontend:** Oracle APEX

## 📜 License

This project is developed for educational and academic purposes.

---

⭐ If you find this project interesting, consider giving this repository a star!

**EduPredict AI – Predict Early, Support Better, Build a Better Future.**
