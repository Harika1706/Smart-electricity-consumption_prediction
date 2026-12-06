# Smart Electricity Consumption Prediction and Analysis System

## Project Overview
This project uses Python and Machine Learning to analyze electricity consumption patterns and predict future electricity usage.

## Objectives
- Analyze daily electricity consumption.
- Calculate total and average electricity usage.
- Identify maximum and minimum consumption.
- Detect high-consumption days.
- Visualize electricity consumption patterns.
- Predict future electricity consumption using Linear Regression.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- CSV

## Project Structure
- dataset/ - Electricity dataset
- graphs/ - Saved electricity consumption graphs
- models/ - Saved Machine Learning model
- analysis.py - Electricity data analysis
- prediction.py - Model training and prediction
- test_model.py - Load saved model and predict
- main.py - Main project execution file

## Features
1. Electricity consumption analysis
2. Statistical calculations
3. Data visualization
4. High-consumption day identification
5. Machine Learning prediction
6. Trained model saving and loading

## Machine Learning Algorithm
Linear Regression

## Sample Prediction
Day: 32

Predicted Electricity Consumption: 12.71 units

## How to Run
1. Install required libraries:
   pip install pandas matplotlib scikit-learn joblib

2. Run the main program:
   python main.py

3. Select an option:
   1 - Electricity Analysis
   2 - Electricity Prediction

## Future Improvements
- Improve prediction accuracy.
- Use larger real-world electricity datasets.
- Add more data visualizations.
