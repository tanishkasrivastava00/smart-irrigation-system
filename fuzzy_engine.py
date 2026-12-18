import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def build_fuzzy_system():
    # Define variables
    soil_moisture = ctrl.Antecedent(np.arange(0, 101, 1), 'soil_moisture')
    temperature = ctrl.Antecedent(np.arange(0, 51, 1), 'temperature')
    humidity = ctrl.Antecedent(np.arange(0, 101, 1), 'humidity')
    irrigation = ctrl.Consequent(np.arange(0, 101, 1), 'irrigation')

    # Membership functions
    soil_moisture['Low'] = fuzz.trapmf(soil_moisture.universe, [0, 0, 25, 45])
    soil_moisture['Medium'] = fuzz.trimf(soil_moisture.universe, [30, 50, 70])
    soil_moisture['High'] = fuzz.trapmf(soil_moisture.universe, [55, 75, 100, 100])

    temperature['Low'] = fuzz.trapmf(temperature.universe, [0, 0, 15, 22])
    temperature['Moderate'] = fuzz.trimf(temperature.universe, [18, 27, 36])
    temperature['High'] = fuzz.trapmf(temperature.universe, [32, 40, 50, 50])

    humidity['Low'] = fuzz.trapmf(humidity.universe, [0, 0, 30, 45])
    humidity['Medium'] = fuzz.trimf(humidity.universe, [35, 55, 75])
    humidity['High'] = fuzz.trapmf(humidity.universe, [65, 80, 100, 100])

    irrigation['Very Low'] = fuzz.trapmf(irrigation.universe, [0, 0, 10, 25])
    irrigation['Low'] = fuzz.trimf(irrigation.universe, [15, 30, 45])
    irrigation['Medium'] = fuzz.trimf(irrigation.universe, [35, 50, 65])
    irrigation['High'] = fuzz.trimf(irrigation.universe, [55, 72, 88])
    irrigation['Very High'] = fuzz.trapmf(irrigation.universe, [80, 92, 100, 100])

    # Mamdani rules
    # Full 3x3x3 (27-rule) Mamdani Rule Base
    rules = [
        # --- Soil Moisture: LOW ---
        ctrl.Rule(soil_moisture['Low'] & temperature['Low'] & humidity['Low'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Low'] & temperature['Low'] & humidity['Medium'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Low'] & temperature['Low'] & humidity['High'], irrigation['Low']),
        ctrl.Rule(soil_moisture['Low'] & temperature['Moderate'] & humidity['Low'], irrigation['High']),
        ctrl.Rule(soil_moisture['Low'] & temperature['Moderate'] & humidity['Medium'], irrigation['High']),
        ctrl.Rule(soil_moisture['Low'] & temperature['Moderate'] & humidity['High'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Low'] & temperature['High'] & humidity['Low'], irrigation['Very High']),
        ctrl.Rule(soil_moisture['Low'] & temperature['High'] & humidity['Medium'], irrigation['Very High']),
        ctrl.Rule(soil_moisture['Low'] & temperature['High'] & humidity['High'], irrigation['High']),

        # --- Soil Moisture: MEDIUM ---
        ctrl.Rule(soil_moisture['Medium'] & temperature['Low'] & humidity['Low'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['Low'] & humidity['Medium'], irrigation['Low']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['Low'] & humidity['High'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['Moderate'] & humidity['Low'], irrigation['High']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['Moderate'] & humidity['Medium'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['Moderate'] & humidity['High'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['High'] & humidity['Low'], irrigation['High']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['High'] & humidity['Medium'], irrigation['Medium']),
        ctrl.Rule(soil_moisture['Medium'] & temperature['High'] & humidity['High'], irrigation['Low']),

        # --- Soil Moisture: HIGH ---
        ctrl.Rule(soil_moisture['High'] & temperature['Low'] & humidity['Low'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['Low'] & humidity['Medium'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['Low'] & humidity['High'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['Moderate'] & humidity['Low'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['Moderate'] & humidity['Medium'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['Moderate'] & humidity['High'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['High'] & humidity['Low'], irrigation['Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['High'] & humidity['Medium'], irrigation['Very Low']),
        ctrl.Rule(soil_moisture['High'] & temperature['High'] & humidity['High'], irrigation['Very Low']),
    ]

    irrigation_ctrl = ctrl.ControlSystem(rules)
    sim = ctrl.ControlSystemSimulation(irrigation_ctrl)
    
    return sim, soil_moisture, temperature, humidity, irrigation

def get_irrigation_category(val):
    if val < 20: return "Very Low"
    elif val < 40: return "Low"
    elif val < 60: return "Medium"
    elif val < 80: return "High"
    else: return "Very High"