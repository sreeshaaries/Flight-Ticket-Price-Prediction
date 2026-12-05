# ✈️ Flight Ticket Price Prediction

## 🚀 Live Demo

Add your Streamlit application link here after deployment.

## 📌 Overview

This project is a **Flight Ticket Price Prediction System** that uses Machine Learning to estimate flight ticket prices based on different travel-related factors.

The system analyzes historical flight data and predicts ticket prices based on:

- Airline
- Source city
- Destination city
- Departure time
- Arrival time
- Number of stops
- Flight duration
- Days left before departure
- Travel class

The application is developed using **Python, Scikit-learn, and Streamlit** to provide an interactive user experience.

---

## 🎯 Problem Statement

Flight ticket prices change depending on several factors, such as airline, travel class, journey duration, and booking time.

Predicting flight ticket prices manually can be difficult because of these changing factors.

---

## 💡 Solution

This project uses Machine Learning to predict estimated flight ticket prices by:

- Analyzing historical flight price data
- Cleaning and preprocessing the dataset
- Exploring relationships between travel features and ticket prices
- Training a Random Forest Regression model
- Evaluating model performance
- Developing an interactive prediction dashboard

---

## ⚙️ Features

- 📊 Exploratory Data Analysis (EDA)
- 🧹 Data cleaning and preprocessing
- 📈 Univariate, bivariate, and multivariate analysis
- 🔍 Identification of important factors affecting ticket prices
- 🤖 Machine Learning model using Random Forest Regressor
- 🎯 Flight ticket price prediction
- 🖥️ Interactive Streamlit dashboard
- ✈️ Airline, source, destination, and class selection
- 💰 Estimated ticket price display

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

---

## 🧠 Machine Learning Workflow

1. Import the flight ticket dataset
2. Understand the dataset structure
3. Perform data cleaning and preprocessing
4. Conduct Exploratory Data Analysis
5. Visualize ticket price patterns
6. Select relevant features
7. Split the dataset into training and testing sets
8. Build a preprocessing and Random Forest Regression pipeline
9. Train the Machine Learning model
10. Evaluate model performance
11. Save the trained model using Joblib
12. Develop the Streamlit dashboard
13. Generate predicted flight ticket prices

---

## 🤖 Machine Learning Algorithm

**Random Forest Regressor**

Random Forest Regression is used to predict continuous numerical values by combining predictions from multiple decision trees.

It helps capture relationships between flight features and ticket prices.

---

## ▶️ Run the Application

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd Flight-Ticket-Price-Prediction
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit application

```bash
python -m streamlit run app.py
```

### Step 5: Open the application

Open the local URL displayed in your terminal.

---

## 📁 Project Structure

```text
Flight-Ticket-Price-Prediction/
│
├── Flight_Ticket_Price_Prediction.ipynb
├── app.py
├── flight_price_model.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
└── images/
    ├── dashboard.png
    ├── prediction.png
    └── analysis_charts.png
```

---

## 📊 Data Analysis

The project includes:

- **Univariate Analysis:** Understanding individual features and their distributions.
- **Bivariate Analysis:** Studying relationships between two variables.
- **Multivariate Analysis:** Understanding how multiple features influence flight ticket prices.

---

## 📌 Key Insights

The analysis helps understand:

- How airline selection influences ticket prices.
- Differences in Economy and Business class prices.
- How flight duration affects ticket prices.
- How the number of days left before departure influences prices.
- Differences in prices across source and destination cities.

---

## 🚀 Future Improvements

- Improve prediction accuracy through hyperparameter tuning.
- Experiment with additional regression algorithms.
- Add more interactive visualizations.
- Improve dashboard design and user experience.
- Deploy the application online.
- Integrate real-time flight price information.

---

## 👩‍💻 Author

**Sreesha V**

---

## ⭐ Note

This project is developed for educational and portfolio purposes. Predictions are estimates based on historical flight data and should not be considered actual or live airline ticket prices.
