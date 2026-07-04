# 📈 Food & Beverage Sales Driver Analysis & Prediction

## 📌 Project Overview

This project is an end-to-end Machine Learning application that analyzes the key factors influencing food and beverage product sales. It combines historical sales data, Google Search trends, and social media activity to predict weekly sales and provide business insights.

The project also includes an interactive Streamlit dashboard that allows users to make real-time sales predictions.

---

## 🎯 Business Problem

Food manufacturers invest heavily in marketing campaigns, but understanding which factors truly influence product sales is challenging.

This project aims to:

* Analyze historical sales trends
* Measure the impact of Google Search Volume
* Measure the impact of Social Media Posts
* Compare performance across different food themes
* Predict future weekly sales using Machine Learning

---

## 📊 Dataset

The project uses multiple datasets including:

* Historical Sales Data
* Google Search Trend Data
* Social Media Data
* Theme Information
* Product Information

These datasets were cleaned, merged, and transformed into a single modeling dataset.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Joblib
* Matplotlib

---

## 🤖 Machine Learning Models

The following regression models were developed and compared:

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor
* Tuned Random Forest (GridSearchCV)

The best-performing model was saved using Joblib and deployed in the Streamlit application.

---

## 📈 Features Used for Prediction

The prediction model uses:

* Google Search Volume
* Social Media Posts
* Week Number
* Year

The application predicts:

**Weekly Sales (Sales Dollars)**

---

## 📊 Business Dashboard

The Streamlit dashboard includes:

* Weekly Sales Prediction
* KPI Cards
* Weekly Sales Trend
* Theme-wise Sales Comparison
* Business Insights
* Opportunity Analysis

---

## 📂 Project Structure

```text
sales-driver-analysis-and-prediction/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── final_dataset.csv
│   ├── google_search_data.csv
│   ├── opportunity_score.csv
│   └── ...
│
├── models/
│   ├── low_carb_model.pkl
│   ├── chicken_model.pkl
│   └── ethnic_model.pkl
│
└── notebooks/
    └── sales_project.ipynb
```

---

## 🚀 How to Run the Project

Clone the repository:

```bash
git clone https://github.com/komaliai/sales-driver-analysis-and-prediction.git
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📌 Results

* Successfully built an end-to-end Machine Learning pipeline.
* Compared multiple regression algorithms.
* Optimized the Random Forest model using GridSearchCV.
* Developed an interactive Streamlit dashboard for business users.
* Generated sales predictions based on marketing and seasonal factors.

---

## 👩‍💻 Author

**Komali Devi Puchakayala**

GitHub: https://github.com/komaliai

