import pandas as pd
import time
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

def train_and_compare_models(data_path="data/processed_data.csv"):
    """
    Trains and compares multiple machine learning models for energy forecasting.
    """
    print("Loading data for AI training...")
    df = pd.read_csv(data_path, index_col='timestamp', parse_dates=True)
    
    # 1. Feature Engineering
    df['hour'] = df.index.hour
    df['day_of_week'] = df.index.dayofweek
    
    X = df[['temperature_c', 'solar_irradiance', 'hour', 'day_of_week']]
    y = df['demand_kw']
    
    # 2. Split the data (80% Train, 20% Test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)
    
    # 3. Define the three models we want to compare
    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
        "XGBoost": XGBRegressor(n_estimators=100, random_state=42)
    }
    
    results = []
    
    print("\n--- Starting Model Comparison ---")
    
    # 4. Loop through each model, train it, time it, and grade it
    for name, model in models.items():
        print(f"Training {name}...")
        
        # Start the digital stopwatch
        start_time = time.time()
        
        # Train the model
        model.fit(X_train, y_train)
        
        # Stop the stopwatch
        end_time = time.time()
        
        # Calculate time spent
        training_time = end_time - start_time
        
        # Grade the model's predictions
        predictions = model.predict(X_test)
        mae = mean_absolute_error(y_test, predictions)
        
        # Calculate Root Mean Squared Error (RMSE)
        rmse = np.sqrt(mean_squared_error(y_test, predictions))
        
        # Save the scores
        results.append({
            "Model": name,
            "MAE (kW)": round(mae, 3),
            "RMSE (kW)": round(rmse, 3),
            "Time (sec)": round(training_time, 4)
        })
        
    # 5. Print a clean, academic data table
    print("\n--- Final Results ---")
    results_df = pd.DataFrame(results)
    print(results_df.to_string(index=False))

if __name__ == "__main__":
    train_and_compare_models()