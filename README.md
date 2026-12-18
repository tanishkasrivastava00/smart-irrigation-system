# 🌱 Smart Irrigation System Using Fuzzy Logic

A fuzzy logic-based decision-support system that estimates optimal irrigation intensity using environmental parameters such as soil moisture, temperature, and relative humidity.

## 📌 Overview

Traditional irrigation systems often rely on fixed threshold values, which may not adequately account for changing environmental conditions.

This project implements a **Mamdani Fuzzy Inference System** to determine irrigation intensity through fuzzy membership functions and rule-based reasoning.

The system also includes a threshold-based baseline model to compare conventional irrigation decisions with fuzzy logic-based recommendations.

## 🎯 Objectives

- Develop an intelligent irrigation decision-support system using fuzzy logic.
- Analyze the influence of soil moisture, temperature, and humidity on irrigation requirements.
- Implement fuzzy membership functions and inference rules.
- Compare fuzzy-based recommendations with a conventional threshold-based approach.
- Visualize membership functions and evaluate different environmental scenarios.

## ⚙️ Technologies Used

- Python
- Streamlit
- Scikit-Fuzzy
- Pandas
- Matplotlib

## 🧠 System Methodology

**Input Parameters**
- Soil Moisture (%)
- Temperature (°C)
- Relative Humidity (%)

**Processing**
- Fuzzification using triangular and trapezoidal membership functions.
- Mamdani fuzzy inference.
- Rule-based decision-making.
- Defuzzification to calculate irrigation intensity.

**Output**
- Recommended Irrigation Intensity (%)
- Linguistic Irrigation Category
- Baseline Irrigation Output (%)

## ✨ Features

- Interactive sensor input controls.
- Mamdani fuzzy inference-based irrigation estimation.
- Visualization of fuzzy membership functions.
- Multiple preset environmental test scenarios.
- Comparison with a threshold-based baseline model.
- Real-time output updates through the Streamlit interface.

## 📂 Project Structure

```text
smart-irrigation-system/
│
├── app.py              # Streamlit application and interface
├── fuzzy_engine.py     # Fuzzy inference system implementation
├── baseline.py         # Threshold-based baseline model
├── .gitignore          # Git ignored files
└── README.md           # Project documentation
```

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/tanishkasrivastava00/smart-irrigation-system.git
```

### 2. Navigate to the project directory

```bash
cd smart-irrigation-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install streamlit pandas matplotlib scikit-fuzzy
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Evaluation

The system provides preset scenarios to evaluate irrigation recommendations under different environmental conditions, including:

- Wet soil conditions.
- Dry and hot conditions.
- Dry, cool, and humid conditions.
- Moderate environmental conditions.
- Moist and mild conditions.

The fuzzy inference output is compared against a threshold-based baseline to examine differences in irrigation recommendations.

## 🔮 Future Improvements

- Integration with real-time IoT soil moisture and environmental sensors.
- Automated water pump control.
- Weather API integration.
- Historical irrigation data analysis.
- Deployment on cloud platforms.

## 👩‍💻 Author

**Tanishka Srivastava**

GitHub: [@tanishkasrivastava00](https://github.com/tanishkasrivastava00)