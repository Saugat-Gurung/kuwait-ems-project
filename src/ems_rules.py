import pandas as pd
from pv_system import PVSystem
from battery import Battery

def run_rule_based_ems(input_file="data/processed_data.csv", output_file="data/rule_based_results.csv"):
    """
    Simulates a standard, non-AI Energy Management System.
    """
    print("Starting Rule-Based EMS Simulation...")
    
    # 1. Load the cleaned environment data
    df = pd.read_csv(input_file, index_col='timestamp', parse_dates=True)
    
    # 2. Initialize our digital twin components
    pv = PVSystem()
    battery = Battery()
    
    # Lists to record the simulation results hour by hour
    grid_draw_record = []
    battery_soc_record = []
    
    # 3. Time Loop: Step through the data hour by hour
    for index, row in df.iterrows():
        demand_kw = row['demand_kw']
        irradiance = row['solar_irradiance']
        
        # Step A: Generate Solar Power
        solar_kw = pv.calculate_power(irradiance)
        
        # Step B: Calculate Net Load (Positive = deficit, Negative = excess)
        net_load = demand_kw - solar_kw
        
        grid_kw = 0.0 # Default assumption
        
        if net_load < 0:
            # We have EXCESS solar power. Charge the battery.
            excess_power = abs(net_load)
            battery.charge(excess_power)
            
        else:
            # We have a DEFICIT. We need more power.
            # Ask the battery to discharge first
            power_from_battery = battery.discharge(net_load)
            
            # If the battery couldn't provide enough, the grid covers the rest
            remaining_deficit = net_load - power_from_battery
            grid_kw = remaining_deficit
            
        # Record the status at the end of the hour
        grid_draw_record.append(grid_kw)
        battery_soc_record.append(battery.current_charge)
        
    # 4. Save the simulation results to our spreadsheet
    df['rule_grid_draw_kw'] = grid_draw_record
    df['rule_battery_soc_kwh'] = battery_soc_record
    
    df.to_csv(output_file)
    print(f"Simulation Complete! Results saved to {output_file}")

if __name__ == "__main__":
    run_rule_based_ems()