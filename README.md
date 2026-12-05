# ✈️ Flight Ticket Price Prediction

## Project Overview
This project predicts estimated flight ticket prices using Machine Learning. It uses flight details such as airline, source city, destination city, travel class, duration and days left before departure.

An interactive web application was developed using Streamlit to allow users to enter flight details and receive an estimated ticket price.

## Objectives
- Analyse flight ticket price patterns.
- Understand how different flight features influence ticket prices.
- Build a Machine Learning regression model.
- Develop an interactive prediction dashboard.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Random Forest Regressor
- Streamlit
- Joblib
- Jupyter Notebook

## Project Features
- Flight price prediction.
- Airline selection.
- Source and destination city selection.
- Departure and arrival time selection.
- Travel class and number of stops.
- Flight duration and days-left inputs.
- Interactive Streamlit interface.
- Exploratory data analysis and visualizations.

## Machine Learning Model
A Random Forest Regressor was trained using a Scikit-learn Pipeline containing preprocessing and regression steps.

## Project Structure
```text
Flight-Ticket-Price-Prediction/
├── Flight_Ticket_Price_Prediction.ipynb
├── app.py
├── flight_price_model.pkl
├── requirements.txt
├── README.md
├── .gitignore
└── images/
    ├── dashboard.png
    ├── prediction.png
    └── analysis_charts.png
```

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Make sure the trained model file is in the project folder.
4. Run the Streamlit application:

```bash
python -m streamlit run app.py
```

5. Open the local URL displayed in the terminal.

## Dataset
The project uses a flight ticket price dataset. Refer to the original dataset source and its usage terms before downloading or redistributing it.

## Model Evaluation
Add your actual model evaluation results here:
- MAE:
- RMSE:
- R² Score:

## Important Note
The model is trained on historical flight data. Predictions are estimates and should not be considered live flight prices.

## Author
Created as a Machine Learning and Python portfolio project.

