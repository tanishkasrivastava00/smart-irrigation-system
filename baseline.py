def threshold_irrigation_baseline(soil_moisture):
    """Simple baseline: recommend watering only when moisture < 35%."""
    if soil_moisture < 35:
        return 80.0
    else:
        return 0.0
    