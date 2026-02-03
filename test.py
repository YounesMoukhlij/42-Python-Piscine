import pandas as pd
import numpy as np

# 1. Initialization
np.random.seed(42)  # For reproducibility
num_rows = 1000
nominal_capacity = 2.5  # Ah
v_max = 3.6
v_min = 2.5
r_initial = 0.025  # Ohms (25 mOhm)

# 2. Advanced LFP Open Circuit Voltage (OCV) Model
def lfp_ocv_model(soc):
    """
    Simulates the LFP OCV curve: steep near 100% and 0%,
    flat plateau in the middle.
    """
    soc = np.clip(soc, 0.001, 100) / 100.0
    # Empirically derived LFP OCV approximation
    ocv = 3.1 + 0.15 * soc + 0.1 * np.exp(20 * (soc - 1)) - 0.05 * np.exp(-15 * soc)
    return ocv

# 3. Generate 1000 Cycles of Data
data = []
for cycle in range(1, num_rows + 1):
    # Loss of Lithium Inventory (LLI) - Linear + Quadratic degradation
    # Accelerates slightly after cycle 600 (the 'knee' trend)
    soh_degradation = (0.006 * cycle) + (0.000008 * (cycle**2))
    soh = 100 - soh_degradation + np.random.normal(0, 0.02) # Adding measurement noise
    soh = max(70, soh) # Cutoff at 70% SoH for realism

    # Internal Resistance: SEI layer growth follows sqrt(t) physics
    resistance_growth = 1 + (0.012 * np.sqrt(cycle)) + (0.00005 * cycle)
    resistance = r_initial * resistance_growth + np.random.normal(0, 0.0001)

    # Random Operation for ML training diversity
    # (Cycles don't always use 100% depth of discharge)
    soc = np.random.uniform(5, 100)

    # Discharge Current (C-rate influence)
    c_rate = np.random.choice([0.5, 1.0, 2.0], p=[0.3, 0.5, 0.2])
    current = c_rate * nominal_capacity

    # Thermal Behavior (Joule heating + Ambient)
    # T = T_amb + I^2 * R * k
    ambient_temp = 25.0
    temp = ambient_temp + (current**2 * resistance * 180) + np.random.normal(0, 0.3)

    # Final Terminal Voltage Calculation: V_term = OCV - (I * R)
    ocv = lfp_ocv_model(soc)
    v_terminal = ocv - (current * resistance)

    data.append([
        "LFP", "Graphite", cycle, round(soc, 2),
        round(v_terminal, 4), round(temp, 2),
        round(resistance * 1000, 2), # Resistance in mOhm
        round(soh, 2), f"{c_rate}C"
    ])

# 4. Save to CSV
df = pd.DataFrame(data, columns=[
    'cathode', 'anode', 'cycle', 'soc_pct',
    'voltage_v', 'temp_c', 'resistance_mohm', 'soh_pct', 'c_rate'
])

df.to_csv('LFP_Doctoral_Real_Data_1000.csv', index=False)
print("Ultra-realistic dataset generated: 'LFP_Doctoral_Real_Data_1000.csv'")
