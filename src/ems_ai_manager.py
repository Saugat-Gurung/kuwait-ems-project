import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from pv_system import PVSystem
from battery import Battery

def run_ai_based_ems(data_path="data/processed_data.csv", output_file="data/ai_based_results.csv"):
    """
    Simulates a Proactive Energy Management System using Machine Learning forecasts.
    """
    print("Step 1: Training the AI Brain (Random Forest)...")
    df = pd.read_csv(data_path, index_col='timestamp', parse_dates=True)
    df['hour'] = df.index.hour
    df['day_of_week'] = df.index.dayofweek
    
    # Train the model on the full dataset so it knows the environment
    X = df[['temperature_c', 'solar_irradiance', 'hour', 'day_of_week']]
    y = df['demand_kw']
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    print("Step 2: Starting Proactive AI Simulation...")
    pv = PVSystem()
    battery = Battery()
    
    grid_draw_record = []
    battery_soc_record = []
    
    # Time Loop: Step through the data hour by hour
    for i in range(len(df)):
        row = df.iloc[i]
        
        demand_kw = row['demand_kw']
        irradiance = row['solar_irradiance']
        
        # Calculate Solar Power and Net Load
        solar_kw = pv.calculate_power(irradiance)
        net_load = demand_kw - solar_kw
        grid_kw = 0.0 
        
        if net_load < 0:
            # We have EXCESS solar power. Charge the battery.
            excess_power = abs(net_load)
            battery.charge(excess_power)
            
        else:
            # We have a DEFICIT. Time for the AI to make a proactive decision.
            
            # 1. Look ahead up to 12 hours
            look_ahead_steps = min(12, len(df) - i - 1)
            
            if look_ahead_steps > 0:
                future_X = df[['temperature_c', 'solar_irradiance', 'hour', 'day_of_week']].iloc[i+1 : i+1+look_ahead_steps]
                future_demand = model.predict(future_X)
                predicted_peak = np.max(future_demand)
            else:
                predicted_peak = demand_kw
            
            # 2. The Peak Shaving Logic
            # Only use the battery if current demand is near the predicted daily peak (85% threshold)
            if demand_kw >= (predicted_peak * 0.85):
                power_from_battery = battery.discharge(net_load)
                grid_kw = net_load - power_from_battery
            else:
                # Save the battery for later! Take the hit from the grid now.
                grid_kw = net_load
                
        # Record the status
        grid_draw_record.append(grid_kw)
        battery_soc_record.append(battery.current_charge)
        
    # Save the simulation results
    df['ai_grid_draw_kw'] = grid_draw_record
    df['ai_battery_soc_kwh'] = battery_soc_record
    
    df.to_csv(output_file)
    print(f"Simulation Complete! Results saved to {output_file}")

if __name__ == "__main__":
    run_ai_based_ems()