# Internship-Project
# Heart Disease Prediction Using Machine Learning

## 📌 Project Overview

**Heart Disease Prediction Using Machine Learning** is a classification project developed to predict potential heart disease risk using patient health information.

The project uses machine learning techniques to analyze various health-related factors, including age, gender, cholesterol levels, blood pressure, smoking habits, diabetes, BMI, and glucose levels.

A Flask-based web application is developed to allow users to enter patient details and receive prediction results through a user-friendly interface.


## 📂 Project Structure

```text
Internship-Project/
│
├── Data/
│   └── heart_disease.csv
│
├── Models/
│   └── heart_disease_model.pkl
│
├── Notebooks/
│   ├── .gitkeep
│   └── Eda.ipynb
│
├── Templates/
│   └── index.html
│
├── Project_report_pdf
├── README.md
├── Requirements.txt
└── app.py
```

## 📌 Project Overview

**Heart Disease Prediction Using Machine Learning** is a classification project developed to predict potential heart disease risk using patient health information.

## 🎯 Project Objectives

- Analyze patient health information to identify potential heart disease risk.
- Perform data cleaning and validation.
- Conduct Exploratory Data Analysis (EDA).
- Apply data preprocessing and feature encoding techniques.
- Build and evaluate machine learning classification models.
- Select a suitable classification model.
- Integrate the trained model with a Flask web application.

## 🛠️ Technologies Used

| Category             | Technologies              |
| -------------------- | ------------------------- |
| Programming Language | Python                    |
| Data Analysis        | Pandas, NumPy             |
| Data Visualization   | Matplotlib, Seaborn       |
| Machine Learning     | Scikit-learn              |
| Web Framework        | Flask                     |
| Model Serialization  | Joblib                    |
| Development Tools    | Jupyter Notebook, VS Code |
| Version Control      | Git, GitHub               |

## 📂 Dataset Information

The dataset contains 4,238 records and 16 columns, including the target variable.

### Features

- Gender
- Age
- Education
- Current Smoker
- Cigarettes Per Day
- Blood Pressure Medication
- Prevalent Stroke
- Prevalent Hypertension
- Diabetes
- Total Cholesterol
- Systolic Blood Pressure
- Diastolic Blood Pressure
- BMI
- Heart Rate
- Glucose

## 🔄 Project Workflow

1. Data Collection
2. Data Cleaning and Validation
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Encoding
6. Train-Test Split
7. Machine Learning Model Training
8. Model Evaluation
9. Model Selection
10. Flask Web Application Development

## 🤖 Machine Learning Algorithms

The following classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

### Selected Model: Logistic Regression

Logistic Regression was selected as the final model based on its evaluation results.

### Model Evaluation Results

| Evaluation Metric |  Score |
| ----------------- | -----: |
| Accuracy          | 66.86% |
| Precision         | 25.16% |
| Recall            | 59.69% |
| F1-Score          | 35.40% |
| ROC-AUC           | 69.55% |

## 🌐 Flask Web Application

The trained Logistic Regression pipeline is integrated into a Flask web application.

### Application Features

- User-friendly web interface.
- Patient health information input.
- 15 patient input features.
- Machine learning-based prediction.
- Displays prediction results on the webpage.
- Handles prediction requests through the Flask `/predict` route.

### Prediction Results

The application displays one of the following results:

- Higher predicted heart disease risk.
- Lower predicted heart disease risk.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Internship-Project.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Internship-Project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r Requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

### Step 7: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

Enter the required patient details and click the **Predict Heart Disease Risk** button to view the prediction.

## 🚀 Future Enhancements

- Improve model performance through hyperparameter tuning.
- Explore additional machine learning algorithms.
- Enhance the web application interface.
- Deploy the application on a cloud platform.
- Improve prediction reliability through further validation.



