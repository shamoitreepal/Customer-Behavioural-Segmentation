# Customer Behavioural Segmentation & Predictive Analytics

## 1. Project Overview

This project analyses customer purchasing behaviour using the UCI Online Retail dataset. It combines customer segmentation, cohort retention analysis, churn prediction, historical customer value analysis, and retention strategy development.

The objective is to identify meaningful customer groups, understand purchasing patterns, and generate actionable insights for customer retention.

## 2. Dataset

**Source:** UCI Machine Learning Repository — Online Retail Dataset.

- Original transactions: 541,909
- Cleaned transactions: 392,692
- Unique customers: 4,338
- Unique invoices: 18,532

Data cleaning involved handling missing customer IDs, removing duplicate records, excluding cancelled invoices, and filtering invalid quantities and prices.

## 3. Project Methodology

### A. Customer Segmentation

- Exploratory Data Analysis
- RFM feature engineering
- Behavioural feature construction
- Log transformation and standardisation
- K-Means clustering
- Agglomerative Hierarchical Clustering
- Cluster evaluation
- PCA visualisation
- Customer profiling

### B. Customer Retention

- Cohort identification
- Monthly cohort retention analysis
- Retention heatmap visualisation

### C. Predictive Churn Modelling

- Defined churn using a 90-day inactivity period
- Logistic Regression
- Random Forest
- Train-test evaluation
- ROC-AUC, PR-AUC and accuracy comparison

### D. Model Explainability

- SHAP-based feature importance
- Individual prediction explanations
- Interpretation of churn-related behavioural features

### E. Historical Customer Value

- Historical customer revenue
- Order frequency
- Average order value
- Historical monthly customer value
- Low, medium and high value segmentation

### F. Retention Strategy Analysis

- Customer value classification
- Predicted churn risk classification
- Retention priority identification
- Segment-level retention analysis

## 4. Key Results

### Customer Segmentation

- Customers analysed: 4,338
- K-Means clusters: 2
- K-Means silhouette score: 0.367
- Variance explained by first two PCA components: 80.9%

### Churn Prediction

| Model | ROC-AUC | PR-AUC | Accuracy |
|---|---:|---:|---:|
| Logistic Regression | 0.724 | 0.631 | 0.666 |
| Random Forest | 0.696 | 0.594 | 0.636 |

Logistic Regression was selected based on its comparative performance.

The held-out test set contains 674 customers.

### SHAP Explainability

Customer frequency was the strongest contributor to the model's churn predictions, followed by monetary value and average order value.

SHAP values describe model behaviour and should not be interpreted as causal effects.

## 5. Interactive Dashboard

The Streamlit dashboard contains six sections:

1. Customer Segmentation
2. Customer Retention
3. Churn Analysis
4. Churn Explainability
5. Customer Lifetime Value
6. Retention Strategy

## 6. Technology Stack

- **Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualisation:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn, SciPy
- **Explainability:** SHAP
- **Dashboard:** Streamlit
- **Environment:** Jupyter Notebook

## 7. Project Structure

```text
Customer_Behavioural_Segmentation/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── customer_segmentation.ipynb
├── outputs/
│   ├── figures/
│   └── results/
└── dashboard/
```

## 8. How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Prepare the dataset

Download the UCI Online Retail dataset and place `Online_Retail.xlsx` inside `data/raw/`.

### Run the notebook

Open `notebooks/customer_segmentation.ipynb` and execute the analysis cells in order to generate the processed data and dashboard files.

### Launch the dashboard

```bash
streamlit run app.py
```

## 9. Limitations

- The dataset covers a limited historical period.
- Churn is operationally defined as 90 days without a subsequent purchase.
- Historical customer value is descriptive, not a predictive lifetime value estimate.
- Model performance reflects the available dataset and evaluation split.
- SHAP explanations indicate model contributions, not causal relationships.
- Retention priorities are analytical recommendations; intervention effectiveness has not been experimentally tested.

## 10. Project Objective

The project demonstrates an end-to-end customer analytics workflow, connecting transactional data processing, behavioural segmentation, predictive modelling, model explainability, and business-oriented customer retention analysis.