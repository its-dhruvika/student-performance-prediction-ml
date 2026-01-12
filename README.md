# Student Performance Prediction System

An AI-based machine learning project that predicts whether a student is likely to pass or fail based on academic and behavioral features.

---

## Problem Statement
Educational institutions often struggle to identify students who are at risk of failing early. This project aims to analyze student data and predict academic outcomes using machine learning techniques.

---

## Features
- Data preprocessing using Pandas
- Machine learning model training using Logistic Regression
- Performance evaluation using accuracy score
- Modular and scalable project structure

---

## Tech Stack
- Python
- Pandas
- scikit-learn

---

## Dataset
The dataset includes the following features:
- Attendance percentage
- Daily study hours
- Previous exam score

Target variable:
- `final_result` (1 = Pass, 0 = Fail)

---

## How It Works
1. Loads student data from a CSV file
2. Splits data into features and labels
3. Trains a machine learning classification model
4. Evaluates model accuracy on test data

---

## How to Run
```bash
pip install -r requirements.txt
python main.py
