"""
Smart irrigation strategy: irrigate before heat waves, otherwise use stress threshold.
"""

def smart_strategy(day, soil_water, t_max):
    """
    Smart timing: irrigate before heat waves (>28°C) if soil is moderately dry.
    Otherwise, fall back to stress threshold (25%).
    """
    FIELD_CAPACITY = 100.0
    IRRIGATION_DOSE = 25.0
    fallback = FIELD_CAPACITY * 0.25
    smart_threshold = FIELD_CAPACITY * 0.40
    
    if t_max > 28.0 and soil_water < smart_threshold:
        return IRRIGATION_DOSE * 1.5
    elif soil_water < fallback:
        return IRRIGATION_DOSE
    return 0.0