import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_academic_plots():
    """Generates high-resolution graphs for the EMS research paper."""
    print("Loading data for visualization...")
    
    # 1. Load Data
    df_rule = pd.read_csv("data/rule_based_results.csv", index_col='timestamp', parse_dates=True)
    df_ai = pd.read_csv("data/ai_based_results.csv", index_col='timestamp', parse_dates=True)
    
    # Merge them together for easy plotting
    df = df_rule[['demand_kw', 'rule_grid_draw_kw', 'rule_battery_soc_kwh']].copy()
    df['ai_grid_draw_kw'] = df_ai['ai_grid_draw_kw']
    df['ai_battery_soc_kwh'] = df_ai['ai_battery_soc_kwh']
    
    # Ensure a folder exists to save our images
    os.makedirs("visualizations", exist_ok=True)
    
    # Set the visual style to look like a professional research paper
    sns.set_theme(style="whitegrid")
    
    # ---------------------------------------------------------
    # PLOT 1: The 48-Hour Peak Shaving Comparison
    # ---------------------------------------------------------
    print("Generating Plot 1: 48-Hour Peak Shaving...")
    # We slice out just Jan 2nd and Jan 3rd to make the chart readable
    subset = df.loc['2023-01-01 00:00:00':'2023-01-07 23:00:00']
    
    plt.figure(figsize=(12, 6))
    plt.plot(subset.index, subset['demand_kw'], label='Original House Demand', color='gray', linestyle='--')
    plt.plot(subset.index, subset['rule_grid_draw_kw'], label='Rule-Based Grid Draw', color='red', alpha=0.7)
    plt.plot(subset.index, subset['ai_grid_draw_kw'], label='AI-Based Grid Draw', color='blue', linewidth=2)
    
    plt.title('Grid Power Draw Comparison: Rule-Based vs. AI-Based (48-Hour Window)', fontsize=14, fontweight='bold')
    plt.ylabel('Power Drawn from Grid (kW)', fontsize=12)
    plt.xlabel('Time', fontsize=12)
    plt.legend()
    plt.tight_layout()
    # Save as a high-resolution image (300 dpi is required for most academic journals)
    plt.savefig('visualizations/figure1_grid_draw_comparison.png', dpi=300)
    plt.close()

    # ---------------------------------------------------------
    # PLOT 2: Battery State of Charge (SOC) Strategy
    # ---------------------------------------------------------
    print("Generating Plot 2: Battery Strategy...")
    plt.figure(figsize=(12, 6))
    plt.plot(subset.index, subset['rule_battery_soc_kwh'], label='Rule-Based Battery Charge', color='red', alpha=0.7)
    plt.plot(subset.index, subset['ai_battery_soc_kwh'], label='AI-Based Battery Charge', color='green', linewidth=2)
    
    plt.title('Battery Storage Strategy: Reactive vs. Proactive (48-Hour Window)', fontsize=14, fontweight='bold')
    plt.ylabel('Energy Stored in Battery (kWh)', fontsize=12)
    plt.xlabel('Time', fontsize=12)
    plt.legend()
    plt.tight_layout()
    plt.savefig('visualizations/figure2_battery_strategy.png', dpi=300)
    plt.close()

    print("Success! High-resolution charts saved to the 'visualizations' folder.")

if __name__ == "__main__":
    generate_academic_plots()