# Industrial Predictive Maintenance System

## Project Overview
This project is a Python-based industrial predictive maintenance application. It demonstrates engine health monitoring, Remaining Useful Life (RUL) prediction, and vibration signal analysis using simulated data.

## Objectives
- Generate simulated industrial sensor readings.
- Estimate the Remaining Useful Life of an engine.
- Analyse vibration signals.
- Display results through an interactive dashboard.

## Technologies Used
- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib
- SciPy
- Scikit-learn

## Main Features
1. Engine Monitoring Dashboard
2. Remaining Useful Life Prediction using Random Forest Regression
3. Vibration RMS calculation
4. Frequency analysis using FFT
5. Vibration spectrogram visualization

## Installation
Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py
```

## Data Description
The application uses simulated engine sensor data generated using Python. Users can also upload a CSV file containing vibration readings for signal analysis.

## Conclusion
This project demonstrates how Python programming, data processing, machine learning, and visualization can be combined to create a basic predictive maintenance application.

**Note:** This is an educational prototype. Its simulated data and predictions are not validated for real industrial use.