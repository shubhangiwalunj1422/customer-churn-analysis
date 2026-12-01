# Customer Churn Analysis and Prediction System

## Data Quality Assessment Report

1. Project Overview:

This project focuses on analyzing customer churn data to identify the factors that influence customer cancellations and build a machine learning model to predict customer churn.

2. Dataset Overview: 

- Dataset Name: Customer Churn Dataset
- Total Rows: 8120
- Total Columns: 26
- Unique Customers: 8000
- Data Format: CSV
- Analysis Tool: Python (Pandas, NumPy, Matplotlib, Seaborn)
  
3. Missing Values Assessment:

The dataset contains missing values in the following columns:

| Column Name | Missing Values | Missing Percentage |

| churn_date | 6138 | 75.59% |
| churn_reason | 6078 | 74.85% |
| avg_resolution_hrs | 2477 | 30.50% |
| nps_score | 977 | 12.03% |
| age | 244 | 3.00% |
| avg_weekly_usage_hrs | 205 | 2.52% |
| payment_method | 160 | 1.97% |
| city | 124 | 1.53% |

Observation:
The columns `churn_date` and `churn_reason` contain a high number of missing values. These missing values may be expected for customers who have not churned. Other missing values will be investigated and handled during the data cleaning phase.

 4. Duplicate Records Assessment:

The dataset was checked for duplicate records.

- Total exact duplicate rows found: 90
- Records remaining after removing exact duplicates: 8030
- Unique customer IDs in the original dataset: 8000
- Duplicate customer IDs after removing exact duplicates: 30
- These duplicate customer records have a difference of ₹1 in monthly_charges. They require further investigation before deciding how to handle them.

Observation:

Some customer IDs appear more than once even after removing exact duplicate rows. On investigation, these records have a difference in the `monthly_charges` column of ₹1. These records require further investigation before deciding how to handle them.

Exact duplicate rows will be removed during the data cleaning phase. The original raw dataset will remain unchanged.

## 5. Inconsistent Categorical Values:

Some categorical columns contain inconsistent spellings, different letter cases, and short forms.

Issues identified:

1. Gender: Values such as `Male`, `male`, `M`, `Female`, `f`, `Femal`, and `FEMALE` were found.
2. Churn: Values such as `Yes`, `yes`, `Y`, `1`, `No`, `NO`, `N`, and `0` were found.
3. Plan Type: Values such as `Basic`, `basic`, `PREMIUM`, `premium`, and `Std` were found.
4. Payment Method: Values such as `Netbanking`, `upi`, and `CC` were found.
5. City: Different spellings were found, such as `Bangalore`, `BENGALURU`, `Bombay`, and `ahmedabad`.

Observation:

These inconsistencies may affect data analysis and model performance. The values will be standardized during the data cleaning phase. Ambiguous values such as `Delhi NCR` will be investigated before making changes.

## 6. Invalid Numeric Values and Outliers:

The numerical columns were checked for invalid values and potential outliers.

Issues identified:

| Column Name | Observed Issue | Action Taken |

| age | Invalid values: -3 and 999 | Corrected using median; range 18–70 |
| tenure_months | Negative value: -47.4 | Replaced invalid value with median; minimum 0.5 |
| avg_weekly_usage_hrs | Maximum value: 300 | Corrected using median; maximum 168 |
| monthly_charges | Maximum value: 10798.32 | Corrected using median; maximum 1967.10 |
| avg_resolution_hrs | Missing values: 2477; maximum: 111.6 | Missing values filled using median |

Observation:

Invalid values and potential outliers may affect statistical analysis and model performance. These values will be investigated and handled carefully during the data cleaning phase.

 ## 7. Conclusion and Next Steps:

The identified data quality issues were investigated and handled using Python and Pandas. Missing values were imputed, categorical values standardized, and invalid numeric values corrected. The cleaned dataset was saved in the processed folder. The original raw dataset remains unchanged.