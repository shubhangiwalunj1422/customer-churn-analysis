
# Customer Churn Analysis and Prediction System

## 1. Introduction

Customer churn refers to customers who stop using a company's services. This project focuses on analyzing customer data and predicting customer churn using Machine Learning techniques.

The main purpose is to identify customers who are likely to leave and help businesses improve customer retention.

## 2. Project Objectives

- Analyze customer data.
- Identify missing values and duplicate records.
- Perform data cleaning and preprocessing.
- Understand customer behavior through EDA.
- Build machine learning models for churn prediction.
- Identify important factors affecting customer churn.
- Provide business recommendations.

## 3. Dataset Description

The project uses a customer churn dataset containing customer information, subscription details, usage patterns, billing information and churn status.

**Original Dataset:** 8120 records

**Cleaned Dataset:** 8030 records

**Total Features:** 26

## 4. Data Cleaning and Preprocessing

The following operations were performed:

- Removed duplicate records.
- Standardized categorical values.
- Handled missing values.
- Corrected invalid age values.
- Handled invalid tenure values.
- Converted total charges into numeric format.
- Handled unusually high monthly charges.
- Saved the cleaned dataset.

The final cleaned dataset contains 8030 rows and 26 columns.

## 5. Exploratory Data Analysis (EDA)

EDA was performed to understand customer behavior and churn patterns.

The following analyses were conducted:

- Customer churn distribution.
- Churn by plan type.
- Churn by billing cycle.
- Churn by city tier.
- Churn by payment method.
- Churn by customer tenure.
- Churn by customer channel.
- Correlation analysis.

## 6. Machine Learning Models

Two machine learning algorithms were implemented:

### 6.1 Logistic Regression

Logistic Regression was used as the first classification model.

- Accuracy: 76.96%
- ROC-AUC: 74.51%
- Churn Recall: 25%

### 6.2 Random Forest

Random Forest was used as the second classification model.

- Accuracy: 73.66%
- ROC-AUC: 73.65%
- Churn Recall: 39%

## 7. Cross-Validation

Five-fold cross-validation was performed on the Random Forest model.

**Average Accuracy: 74.60%**

## 8. Hyperparameter Tuning

GridSearchCV was used to identify the best Random Forest parameters.

Best Parameters:

- n_estimators: 200
- max_depth: 10

Best Cross-Validation F1-Score: 50.27%

## 9. Final Tuned Model Results

The tuned Random Forest model achieved:

- Accuracy: 69%
- Precision: 43%
- Recall: 69%
- F1-Score: 53%

The improved recall indicates that the tuned model identifies more customers who are likely to churn.

## 10. Feature-Engineered Random Forest Results

The feature-engineered Random Forest model achieved:

- Accuracy: 68.80%
- Precision: 42%
- Recall: 63.18%
- F1-Score: 50.35%
- ROC-AUC: 73.20%

The new model achieved lower accuracy than the previous model but improved churn detection compared to the original Random Forest model. It identifies more potential churn customers, although some false positive predictions remain.

## 11. Business Recommendations

Based on the analysis, the following recommendations are suggested:

1. Provide special offers to customers with low tenure.
2. Improve services for customer groups with high churn rates.
3. Offer flexible billing and payment options.
4. Improve customer support services.
5. Introduce loyalty programs to retain existing customers.

## 12. Conclusion

The Customer Churn Analysis and Prediction System helps identify customers who are likely to leave a service.

The project includes data cleaning, exploratory data analysis, machine learning model development and evaluation.

The tuned Random Forest model achieved 69% churn recall, making it more effective at identifying potential churn customers than the initial Random Forest model.

This project demonstrates how data analytics and machine learning can support customer retention strategies.

## 13. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Joblib


## Data Quality Issue Summary

| Issue | Count | Action Taken |
|---|---:|---|
| Invalid Age | 47 | Invalid values handled using median |
| Invalid Tenure | 30 | Negative values handled using median |
| Invalid Usage Hours | 12 | Invalid values handled using median |
| Invalid Total Charges | 0 | No invalid values found |
| Churn = Yes, Date Missing | 23 | Requires verification |
| Churn = No, Date Present | 7 | Requires verification |
| Churn = Yes, Reason Missing | 23 | Requires verification |
| Churn = No, Reason Present | 67 | Requires verification |

## Data Leakage Prevention

The columns `churn_date` and `churn_reason` were excluded from model training because they contain information related to the churn outcome. Using them could cause data leakage and produce misleading model results.