# Customer Churn Analysis and Prediction System

## Project Overview
This project focuses on analyzing customer churn and predicting which customers are likely to leave a service using Machine Learning techniques.

## Project Objectives
- Understand customer behavior.
- Clean and preprocess customer data.
- Perform Exploratory Data Analysis (EDA).
- Build machine learning models.
- Identify factors affecting customer churn.
- Provide business recommendations to improve customer retention.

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

## Feature Engineering
The following features were created:
- Tickets per Month
- Price per Usage Hour
- Tenure Band
- Engagement Score

## Latest Model Performance

| Metric | Random Forest |
|---|---:|
| Accuracy | 68.24% |
| Precision | 41% |
| Recall | 63% |
| F1-Score | 50% |
| ROC-AUC | 73.05% |

The model identifies approximately 63% of actual churn customers in the test dataset.

## Model Evaluation
The model was evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix

Confusion Matrix:
```text
[[843 361]
 [149 253]]
```

## Business Insights
The project analyzes customer churn based on:
- Plan Type
- Billing Cycle
- City Tier
- Payment Method
- Customer Tenure
- Customer Channel

## Project Structure
```text
customer_churn_analysis/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── models/
├── reports/
├── Requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install -r Requirements.txt
```

## Project Deliverables
- Cleaned Customer Dataset
- Data Quality Assessment Report
- EDA Notebooks
- Trained Machine Learning Model
- Model Evaluation Report
- Business Insights Report
- Customer Churn Prediction Output

## Conclusion
This project uses Machine Learning to identify potential customer churn and provides business insights that can help improve customer retention.

## How to Run the Project

1. Clone or download the repository.
2. Install dependencies using:
   pip install -r Requirements.txt
3. Open the project folder.
4. Navigate to the src folder.
5. Run the training script:
   python Train.py
6. Check the model evaluation results and generated prediction CSV in the reports folder.