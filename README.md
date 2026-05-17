# 🧠 Student Mental Health & Depression Prediction System

A Machine Learning project that predicts whether a student may experience depression based academic performance, personal information, anxiety, oanic attacks, and treatment history.

Built using:
- Python
- Scikit-learn
- Pandas
- Streamlit

---

# Project Overview

Mental Health is an important issue among students.
This project uses Machine Learning classification models to analyze student data and predict depression risk.

The system takes student details as input and predicts:
- Depression Risk
- Mental Health Status

---

# Features

- Student Depression Prediction
- Interactive Streamlit Web App
- Multiple ML Models Comparison
- Data Preprocessing & Scaling
- Clean User Interface
- Real-time Prediction

---

# Dataset Features

The dataset contains:
- Gender
- Age
- Course
- Current Year
- CGPA
- Marital Status
- Anxiety
- Panic Attacks
- Specialist Treatment

- Target Variable: Depression

---

# Machine Learning Models Used

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Naive Bayes
- Decision Tree
- Support Vector Machine (SVM)

---

# Model Performance

| Model | Accuracy Score |
|-------|----------------|
| Logistic Regression | 71% |
| KNN | 71% |
| Naive Bayes | 80% |
| Decision Tree | 66% |
| SVM | 76% |

✅ Best Model: **Naive Bayes**

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

---

# Project Structure

```bash
student_mental_health_model/
│
├── app3.py
├── requirements.txt
├── student_mental_health_dataset.csv
├── student_mental_health_knn_model.pkl
├── scaler.pkl
├── columns.pkl
├── README.md
└── student_mental_health_project.ipynb
```

---

# Run Locally

Install libraries:
```bash
pip install -r requirements.txt
```

Run app:
```bash
streamlit run app3.py
```

---

# Deployment

This project is deployed using Streamlit Cloud.

# Author

Mansi Nakum
