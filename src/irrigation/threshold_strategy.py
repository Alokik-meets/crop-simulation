"""
Stress irrigation strategy: irrigate only when soil water drops below 25%.
"""

def threshold_strategy(day, soil_water, t_max):
    """Irrigate when soil water drops below 25% of field capacity."""
    FIELD_CAPACITY = 100.0
    IRRIGATION_DOSE = 25.0
    threshold = FIELD_CAPACITY * 0.25
    if soil_water < threshold:
        return IRRIGATION_DOSE
    return 0.0