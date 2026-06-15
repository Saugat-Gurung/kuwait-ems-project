import pandas as pd

def evaluate_performance():
    """
    Compares the Rule-Based and AI-Based Energy Management Systems.
    """
    print("Loading simulation results...")
    
    # Load both results files
    df_rule = pd.read_csv("data/rule_based_results.csv")
    df_ai = pd.read_csv("data/ai_based_results.csv")
    
    # 1. Total Grid Consumption (Sum of all energy pulled from the grid)
    # We only sum values greater than 0 (ignoring times we sent power back)
    rule_total_grid = df_rule['rule_grid_draw_kw'][df_rule['rule_grid_draw_kw'] > 0].sum()
    ai_total_grid = df_ai['ai_grid_draw_kw'][df_ai['ai_grid_draw_kw'] > 0].sum()
    
    # 2. Peak Shaving Capability (The maximum stress placed on the grid at any one time)
    rule_peak = df_rule['rule_grid_draw_kw'].max()
    ai_peak = df_ai['ai_grid_draw_kw'].max()
    
    # Calculate percentage improvements
    grid_reduction = ((rule_total_grid - ai_total_grid) / rule_total_grid) * 100
    peak_reduction = ((rule_peak - ai_peak) / rule_peak) * 100
    
    # Print the final academic data table
    print("\n===========================================")
    print("      FINAL SYSTEM PERFORMANCE REPORT      ")
    print("===========================================")
    print(f"1. Total Grid Energy Consumed:")
    print(f"   - Rule-Based: {rule_total_grid:.2f} kWh")
    print(f"   - AI-Based:   {ai_total_grid:.2f} kWh")
    print(f"   -> AI Improvement: Reduced grid dependency by {grid_reduction:.1f}%")
    print("-" * 43)
    print(f"2. Peak Grid Draw (Max Stress on Network):")
    print(f"   - Rule-Based: {rule_peak:.2f} kW")
    print(f"   - AI-Based:   {ai_peak:.2f} kW")
    print(f"   -> AI Improvement: Shaved peak demand by {peak_reduction:.1f}%")
    print("===========================================\n")

if __name__ == "__main__":
    evaluate_performance()