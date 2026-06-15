# ⚡ Kuwait Smart Grid: AI-Driven Energy Management System (EMS)

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-orange.svg)
![XGBoost](https://img.shields.io/badge/XGBoost-Forecasting-green.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Engineering-yellow.svg)

## 📖 Project Overview
This project is a software simulation (Digital Twin) of a grid-connected hybrid power system located in Kuwait. It features simulated Photovoltaic (PV) arrays and a Battery Energy Storage System (BESS). The primary objective is to evaluate and compare two distinct energy management strategies:

1. **Rule-Based EMS (Reactive):** A standard control logic algorithm that charges the battery with excess solar power and discharges it immediately during periods of high demand.
2. **AI-Based EMS (Proactive):** An advanced predictive system utilizing a **Random Forest Regressor** to forecast 24-hour electrical load demand, enabling an intelligent **Peak Shaving** strategy.

Meteorological data (Solar Irradiance and Temperature) was sourced directly from the **NASA POWER API**.

## 🚀 Key Features & Architecture
* **Data Engineering Pipeline:** Automated fetching and cleaning of NASA API temporal data, including the generation of synthetic, realistic residential load profiles.
* **Physics Engine Simulation:** Object-Oriented Python classes simulating BESS state-of-charge (SOC) constraints, round-trip efficiency losses, and PV generation ratios.
* **Algorithm Evaluation Arena:** Automated training, timing, and error-calculation (MAE/RMSE) comparing Linear Regression, Random Forest, and XGBoost models.
* **Peak Shaving Logic:** The AI manager dynamically hoards battery capacity, opting to pull from the grid during low-stress morning hours to ensure maximum battery availability during the critical 7:00 PM evening peak.

## 📊 Results & Business Impact
Through rigorous simulation over a continuous dataset, the Random Forest model emerged as the champion forecasting algorithm (MAE: 0.177 kW). 

When applied to the control logic, the AI-Based EMS demonstrated a distinct operational advantage over the Rule-Based system:
* **Total Grid Consumption:** Remained identical (0% difference), governed by the strict physical constraints of the 95% round-trip battery efficiency. 
* **Grid Stability (Peak Shaving):** The AI system successfully reduced the absolute maximum power draw by **2.5%**. By predicting the evening spike, the AI transformed the battery's behavior from rapid, reactive "triangles" into sustained, proactive "plateaus," actively mitigating catastrophic grid stress.

### Visualizations
*(Insert Plot 1: 48-Hour Grid Draw Comparison here)*
`![Grid Draw Comparison](visualizations/figure1_grid_draw_comparison.png)`

*(Insert Plot 2: Battery SOC Strategy here)*
`![Battery Strategy](visualizations/figure2_battery_strategy.png)`

## 💻 Installation & Usage

1. Clone the repository:
```bash
git clone [https://github.com/Saugat-Gurung/kuwait-ems-project.git](https://github.com/Saugat-Gurung/kuwait-ems-project.git)
cd kuwait-ems-project

2. Create a virtual environment and install dependencies:
Bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

3. Run the complete pipeline:

Bash
# Fetch and process NASA data
python src/data_loader.py
python src/data_preprocessor.py

# Run the simulations
python src/ems_rules.py
python src/ems_ai_manager.py

# Evaluate and visualize
python src/evaluation.py
python src/visualization.py

📁 Repository Structure

kuwait-ems-project/
├── data/                   # Processed CSVs and simulation outputs
├── src/                    
│   ├── battery.py          # BESS physics simulation
│   ├── pv_system.py        # Solar array physics simulation
│   ├── data_loader.py      # NASA API integration
│   ├── data_preprocessor.py# Load curve generation
│   ├── ems_rules.py        # Reactive control logic
│   ├── ems_ai.py           # ML Model evaluation (RF vs XGBoost)
│   ├── ems_ai_manager.py   # Proactive predictive control logic
│   ├── evaluation.py       # Peak shaving metric calculation
│   └── visualization.py    # Matplotlib/Seaborn graph generation
├── visualizations/         # 300-DPI publication-ready charts
├── requirements.txt
└── README.md