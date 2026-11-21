
# Customer Churn Analysis and Prediction System

## Project Overview
This project focuses on analyzing customer churn and predicting which customers are likely to leave the service using Machine Learning.

## Project Objectives
- Understand customer behavior.
- Clean and preprocess customer data.
- Perform Exploratory Data Analysis (EDA).
- Build machine learning models.
- Identify important factors affecting customer churn.
- Provide business recommendations to reduce churn.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## Machine Learning Models
1. Logistic Regression
2. Random Forest Classifier

## Project Structure
```text
Customer_Churn_Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Understanding
│   ├── 02_Data_Cleaning
│   ├── 03_EDA
│   ├── 04_Modelling
│   └── 05_Business_Insights
│
├── src/
│   ├── cleaning.py
│   ├── features.py
│   ├── train.py
│   └── evaluate.py
│
├── models/
├── reports/
├── requirements.txt
└── README.md
```
## Feature Engineering
The following features were created to improve model performance:
- Tickets per Month
- Price per Usage Hour
- Tenure Band
- Engagement Score

## Model Performance

| Metric | Old Random Forest | Feature-Engineered Random Forest |
|---|---:|---:|
| Accuracy | 73.66% | 68.80% |
| Recall | 39.00% | 63.18% |
| F1-Score | - | 50.35% |
| ROC-AUC | 73.65% | 73.20% |

The feature-engineered model improves churn detection by identifying more potential churn customers.

## Model Evaluation
The models are evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix
- Cross-Validation

## Business Insights
The project analyzes churn based on:
- Plan Type
- Billing Cycle
- City Tier
- Payment Method
- Customer Tenure
- Customer Channel

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Conclusion
This project helps identify customers who are likely to churn and provides useful insights and recommendations to improve customer retention.
