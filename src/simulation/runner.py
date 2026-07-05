"""
Simulation runner – runs the 120-day crop simulation.
"""

def run_simulation(strategy_func):
    # Constants
    DAYS = 120
    FIELD_CAPACITY = 100.0
    WILTING_POINT = 20.0
    KC_INITIAL = 0.4
    KC_MID = 1.2
    KC_END = 0.6
    RUE = 2.5
    INTERCEPTION = 0.6
    WARMING = 2.0

    def generate_weather(day):
        import math
        import random
        random.seed(day * 42)
        phase = (day / DAYS) * 2 * math.pi
        t_max = 22.0 + 8.0 * math.sin(phase - 0.5) + random.uniform(-2, 2) + WARMING
        t_min = 12.0 + 6.0 * math.sin(phase - 0.5) + random.uniform(-1.5, 1.5) + WARMING
        solar = max(5.0, 18.0 + 8.0 * math.sin(phase + 0.2) + random.uniform(-3, 3))
        return t_max, t_min, solar

    def crop_coefficient(day):
        if day < 30:
            return KC_INITIAL + (KC_MID - KC_INITIAL) * (day / 30)
        elif day < 90:
            return KC_MID
        else:
            progress = (day - 90) / (DAYS - 90)
            return KC_MID - (KC_MID - KC_END) * progress

    def reference_evapotranspiration(solar, t_max, t_min):
        t_avg = (t_max + t_min) / 2.0
        temp_factor = max(0.0, (t_avg - 5.0) / 25.0)
        return solar * 0.408 * (0.7 + 0.3 * temp_factor)

    def water_stress_factor(soil_water):
        available = soil_water - WILTING_POINT
        capacity = FIELD_CAPACITY - WILTING_POINT
        if available <= 0:
            return 0.0
        elif available >= capacity:
            return 1.0
        else:
            return available / capacity

    def daily_biomass_growth(solar, stress):
        intercepted = solar * INTERCEPTION
        growth = RUE * intercepted * stress * 1.0 * 0.01
        return max(0.0, growth)

    soil_water = FIELD_CAPACITY * 0.6
    total_biomass = 0.0
    total_water_used = 0.0
    growth_history = []

    for day in range(1, DAYS + 1):
        t_max, t_min, solar = generate_weather(day)

        if soil_water > FIELD_CAPACITY:
            soil_water = FIELD_CAPACITY

        irrigation = strategy_func(day, soil_water, t_max)
        soil_water += irrigation
        total_water_used += irrigation

        kc = crop_coefficient(day)
        pet = reference_evapotranspiration(solar, t_max, t_min)
        etc = pet * kc
        stress = water_stress_factor(soil_water)
        actual_et = etc * stress
        soil_water -= actual_et
        if soil_water < 0.0:
            soil_water = 0.0

        growth = daily_biomass_growth(solar, stress)
        total_biomass += growth
        if day > DAYS - 15:
            total_biomass *= 0.995

        growth_history.append(total_biomass)

    yield_kg_ha = total_biomass * 10.0
    
    # 👇 THIS IS THE FIXED RETURN LINE (3 values)
    return yield_kg_ha, total_water_used, growth_history