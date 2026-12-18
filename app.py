import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from fuzzy_engine import build_fuzzy_system, get_irrigation_category
from baseline import threshold_irrigation_baseline

st.set_page_config(page_title="Smart Irrigation System", layout="wide")

st.title("🌱 Smart Irrigation System Using Fuzzy Logic")
st.markdown("Decision-support system estimating irrigation intensity using Mamdani Fuzzy Inference.")

sim, soil_moisture, temperature, humidity, irrigation = build_fuzzy_system()

st.sidebar.header("Sensor Inputs")
sm_val = st.sidebar.slider("Soil Moisture (%)", 0.0, 100.0, 45.0, 1.0)
temp_val = st.sidebar.slider("Temperature (°C)", 0.0, 50.0, 30.0, 1.0)
hum_val = st.sidebar.slider("Relative Humidity (%)", 0.0, 100.0, 50.0, 1.0)

sim.input['soil_moisture'] = sm_val
sim.input['temperature'] = temp_val
sim.input['humidity'] = hum_val

try:
    sim.compute()
    fuzzy_output = sim.output['irrigation']
    category = get_irrigation_category(fuzzy_output)
except Exception:
    fuzzy_output = 0.0
    category = "Calculation Error"

baseline_output = threshold_irrigation_baseline(sm_val)

col1, col2, col3 = st.columns(3)
col1.metric("Recommended Intensity (%)", f"{fuzzy_output:.1f}%")
col2.metric("Linguistic Category", category)
col3.metric("Baseline Output (%)", f"{baseline_output:.1f}%")

st.info("**Note:** Result indicates recommended intensity (%), not direct water volume in liters.")
st.divider()

tab1, tab2 = st.tabs(["Membership Functions", "Scenario Evaluation"])

with tab1:
    st.subheader("Fuzzy Membership Sets")
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    
    axes[0, 0].plot(soil_moisture.universe, fuzz.trapmf(soil_moisture.universe, [0, 0, 25, 45]), 'r', label='Low')
    axes[0, 0].plot(soil_moisture.universe, fuzz.trimf(soil_moisture.universe, [30, 50, 70]), 'g', label='Medium')
    axes[0, 0].plot(soil_moisture.universe, fuzz.trapmf(soil_moisture.universe, [55, 75, 100, 100]), 'b', label='High')
    axes[0, 0].set_title("Soil Moisture")
    axes[0, 0].legend()

    axes[0, 1].plot(temperature.universe, fuzz.trapmf(temperature.universe, [0, 0, 15, 22]), 'r', label='Low')
    axes[0, 1].plot(temperature.universe, fuzz.trimf(temperature.universe, [18, 27, 36]), 'g', label='Moderate')
    axes[0, 1].plot(temperature.universe, fuzz.trapmf(temperature.universe, [32, 40, 50, 50]), 'b', label='High')
    axes[0, 1].set_title("Temperature (°C)")
    axes[0, 1].legend()

    axes[1, 0].plot(humidity.universe, fuzz.trapmf(humidity.universe, [0, 0, 30, 45]), 'r', label='Low')
    axes[1, 0].plot(humidity.universe, fuzz.trimf(humidity.universe, [35, 55, 75]), 'g', label='Medium')
    axes[1, 0].plot(humidity.universe, fuzz.trapmf(humidity.universe, [65, 80, 100, 100]), 'b', label='High')
    axes[1, 0].set_title("Relative Humidity (%)")
    axes[1, 0].legend()

    axes[1, 1].plot(irrigation.universe, fuzz.trapmf(irrigation.universe, [0, 0, 10, 25]), 'r', label='Very Low')
    axes[1, 1].plot(irrigation.universe, fuzz.trimf(irrigation.universe, [15, 30, 45]), 'orange', label='Low')
    axes[1, 1].plot(irrigation.universe, fuzz.trimf(irrigation.universe, [35, 50, 65]), 'g', label='Medium')
    axes[1, 1].plot(irrigation.universe, fuzz.trimf(irrigation.universe, [55, 72, 88]), 'b', label='High')
    axes[1, 1].plot(irrigation.universe, fuzz.trapmf(irrigation.universe, [80, 92, 100, 100]), 'purple', label='Very High')
    axes[1, 1].set_title("Irrigation Output (%)")
    axes[1, 1].legend()

    plt.tight_layout()
    st.pyplot(fig)

with tab2:
    st.subheader("Preset Test Scenarios")
    test_cases = [
        {"Case": "A: Wet soil", "Soil Moisture": 90, "Temp": 34, "Humidity": 25},
        {"Case": "B: Dry and hot", "Soil Moisture": 15, "Temp": 40, "Humidity": 25},
        {"Case": "C: Dry, cool, humid", "Soil Moisture": 15, "Temp": 18, "Humidity": 85},
        {"Case": "D: Medium conditions", "Soil Moisture": 50, "Temp": 27, "Humidity": 55},
        {"Case": "E: Moist and mild", "Soil Moisture": 75, "Temp": 22, "Humidity": 65},
    ]

    results = []
    for tc in test_cases:
        sim.input['soil_moisture'] = tc["Soil Moisture"]
        sim.input['temperature'] = tc["Temp"]
        sim.input['humidity'] = tc["Humidity"]
        sim.compute()
        out_val = sim.output['irrigation']
        base_val = threshold_irrigation_baseline(tc["Soil Moisture"])
        
        results.append({
            "Scenario": tc["Case"],
            "Soil Moisture (%)": tc["Soil Moisture"],
            "Temp (°C)": tc["Temp"],
            "Humidity (%)": tc["Humidity"],
            "Fuzzy Output (%)": round(out_val, 1),
            "Fuzzy Category": get_irrigation_category(out_val),
            "Baseline Output (%)": base_val
        })
        
    df_results = pd.DataFrame(results)
    st.dataframe(df_results, use_container_width=True)