import pandas as pd
import numpy as np
import os

def preprocess_data(input_file="data/kuwait_weather_data.csv", output_file="data/processed_data.csv"):
    """
    Cleans NASA weather data and generates a synthetic variable electrical load.
    """
    print("Loading raw NASA data...")
    
    # 1. Load the data
    # The NASA API outputs the timestamp as the index (the unnamed first column)
    df = pd.read_csv(input_file)
    df.rename(columns={df.columns[0]: 'timestamp'}, inplace=True)
    
    # 2. Convert the weird NASA timestamp (YYYYMMDDHH) into a real Datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'], format='%Y%m%d%H')
    df.set_index('timestamp', inplace=True)
    
    # 3. Rename columns to be human-readable
    # ALLSKY_SFC_SW_DWN = Solar Irradiance (Wh/m^2)
    # T2M = Temperature at 2 Meters (Celsius)
    df.rename(columns={'ALLSKY_SFC_SW_DWN': 'solar_irradiance', 'T2M': 'temperature_c'}, inplace=True)
    
    # 4. Generate a synthetic daily load profile (Demand in kW)
    # We create a base load, plus peaks in the morning (8 AM) and evening (7 PM)
    print("Generating synthetic electrical load profile...")
    np.random.seed(42) # Keeps our random numbers the same every time we run it
    
    hours = df.index.hour
    
    # Base electricity usage
    base_load = 1.0 
    
    # Evening peak (around 19:00 / 7 PM)
    evening_peak = 3.0 * np.exp(-0.5 * ((hours - 19) / 2.0)**2)
    
    # Add some random noise to make it realistic
    noise = np.random.normal(0, 0.2, len(df))
    
    # Combine them all, ensuring we don't drop below a minimum usage of 0.5 kW
    df['demand_kw'] = np.clip(base_load + evening_peak + noise, 0.5, None)
    
    # 5. Save the clean data
    df.to_csv(output_file)
    print(f"Data successfully cleaned and saved to {output_file}")

if __name__ == "__main__":
    preprocess_data()