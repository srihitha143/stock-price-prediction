# 📈 Stock Price Prediction API

## Overview

This project implements an **end-to-end machine learning pipeline** to predict the **next-day stock price** using historical market data. The system includes data collection, preprocessing, exploratory data analysis (EDA), machine learning model training, and deployment using a **Flask REST API**.

The goal of this project is to demonstrate both **Data Science and Software Engineering skills** by building a complete pipeline from raw data to a deployable API.

---

## Project Pipeline

1. **Data Collection**

   * Stock market data fetched using Yahoo Finance API.

2. **Data Cleaning**

   * Handling missing values
   * Removing duplicates
   * Formatting date indexes

3. **Feature Engineering**
   Created additional features such as:

   * Daily Returns
   * 20-day Moving Average
   * 50-day Moving Average
   * 20-day Rolling Volatility
   * Price Range

4. **Exploratory Data Analysis (EDA)**
   Visualizations performed:

   * Closing Price Trend
   * Moving Average Comparison
   * Trading Volume Analysis
   * Daily Return Distribution
   * Outlier Detection
   * Correlation Heatmap

5. **Machine Learning Model**

   * Model Used: **Linear Regression**
   * Target Variable: **Next Day Closing Price**
   * Time-series based train-test split used to avoid data leakage.

6. **Model Evaluation**
   Metrics used:

   * R² Score
   * Mean Absolute Error (MAE)
   * Residual Analysis

7. **Model Deployment**
   The trained model is deployed as a **REST API using Flask**.

---

## Project Structure

stock-price-prediction
│
├── app.py                # Flask API for prediction
├── stock_project.ipynb   # Data analysis and model training notebook
├── stock_model.pkl       # Saved trained model
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation


---

## Features Used for Prediction

The model uses the following features:

* Close Price
* 20-Day Moving Average (MA_20)
* 50-Day Moving Average (MA_50)
* 20-Day Volatility
* Price Range (High − Low)

---

## Installation

Clone the repository:


git clone https://github.com/srihitha143/stock-price-prediction.git


Move into the project directory:


cd stock-price-prediction


Install required packages:


pip install -r requirements.txt


---

## Run the API

Start the Flask server:


python app.py


Server will start at:


http://127.0.0.1:5000


---

## API Endpoint

### Predict Next-Day Stock Price

**Endpoint**

```
POST /predict
```

### Example Request

```
{
 "Close": 3800,
 "MA_20": 3780,
 "MA_50": 3720,
 "Volatility_20": 0.012,
 "Price Range": 45
}
```

### Example Response

```
{
 "Predicted Next Day Price": 3812.45
}
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Flask
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## Key Learning Outcomes

* End-to-end machine learning workflow
* Feature engineering for financial data
* Time-series aware model training
* Model evaluation and interpretation
* Deploying ML models as REST APIs
* Version control using Git and GitHub

---

## Future Improvements

Possible enhancements for this project:

* Use advanced models like Random Forest or XGBoost
* Add a Streamlit dashboard for interactive predictions
* Deploy the API on cloud platforms
* Integrate real-time stock data feeds

---

## Author

**Nakka Srihitha**

Machine Learning & Data Science Enthusiast
