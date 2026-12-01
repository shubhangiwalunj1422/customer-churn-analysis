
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
customer_churn_analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_Data_cleaning.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_Modelling.ipynb
│   └── 05_Buisness_Insights.ipynb
│
├── src/
│   ├── Cleaning.py
│   ├── Features.py
│   ├── Train.py
│   └── evalute.py
│
├── models/
├── reports/
├── Requirements.txt
└── README.md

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
## Project Deliverables
- Cleaned Customer Dataset
- Data Quality Assessment Report
- EDA Notebook
- Trained Machine Learning Model
- Model Evaluation Report
- Business Insights and Recommendations
- Customer Churn Prediction Output

## Conclusion
This project helps identify customers who are likely to churn and provides useful insights and recommendations to improve customer retention.
