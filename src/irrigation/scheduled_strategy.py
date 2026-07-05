"""
Full irrigation strategy: keep soil near field capacity (irrigate at 75%).
"""

def scheduled_strategy(day, soil_water, t_max):
    """Irrigate when soil water drops below 75% of field capacity."""
    FIELD_CAPACITY = 100.0
    IRRIGATION_DOSE = 25.0
    threshold = FIELD_CAPACITY * 0.75
    if soil_water < threshold:
        return IRRIGATION_DOSE
    return 0.0