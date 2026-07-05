# Physics-Driven Virtual Crop Simulation – Pseudocode

## Overview
This simulation runs a 120‑day crop growing season under a +2°C warming scenario.
It tests three irrigation strategies and compares their yield and water use.

---

## 1. Weather Generator

**Purpose:** Generate daily weather data for the simulation.

```
FUNCTION generate_weather(day):
    phase = (day / 120) * 2π
    
    # Base weather (temperate summer)
    t_max_base = 22 + 8 * sin(phase - 0.5)
    t_min_base = 12 + 6 * sin(phase - 0.5)
    solar_base = 18 + 8 * sin(phase + 0.2)
    
    # Add random variation + warming
    t_max = t_max_base + random(-2, 2) + 2.0
    t_min = t_min_base + random(-1.5, 1.5) + 2.0
    solar = max(5, solar_base + random(-3, 3))
    
    RETURN t_max, t_min, solar
```

---

## 2. Physics Functions

### 2.1 Crop Coefficient (Kc)

**Purpose:** Determines how much water the crop uses at different growth stages.

```
FUNCTION crop_coefficient(day):
    IF day < 30:
        Kc = 0.4 + (1.2 - 0.4) * (day / 30)
    ELSE IF day < 90:
        Kc = 1.2
    ELSE:
        progress = (day - 90) / (120 - 90)
        Kc = 1.2 - (1.2 - 0.6) * progress
    RETURN Kc
```

### 2.2 Reference Evapotranspiration (ET)

**Purpose:** Calculates how much water would evaporate from a reference crop.

```
FUNCTION reference_ET(solar, t_max, t_min):
    t_avg = (t_max + t_min) / 2
    temp_factor = max(0, (t_avg - 5) / 25)
    ET = solar * 0.408 * (0.7 + 0.3 * temp_factor)
    RETURN ET
```

### 2.3 Water Stress Factor

**Purpose:** Determines how much water stress the plant is experiencing.

```
FUNCTION water_stress_factor(soil_water):
    available = soil_water - 20.0    # Water above wilting point
    capacity = 100.0 - 20.0          # Field capacity - wilting point
    
    IF available <= 0:
        stress = 0.0                 # Plant is dying
    ELSE IF available >= capacity:
        stress = 1.0                 # Plant is fully hydrated
    ELSE:
        stress = available / capacity # Linear interpolation
    RETURN stress
```

### 2.4 Daily Biomass Growth

**Purpose:** Calculates how much the plant grows each day.

```
FUNCTION daily_growth(solar, stress):
    intercepted = solar * 0.6        # 60% of sunlight is captured
    growth = 2.5 * intercepted * stress * 0.01
    RETURN max(0, growth)
```

---

## 3. Irrigation Strategies

### 3.1 Stress Strategy

**Purpose:** Irrigate only when the plant is on the verge of wilting.

```
FUNCTION strategy_stress(day, soil_water, t_max):
    threshold = 100.0 * 0.25         # 25% of field capacity
    
    IF soil_water < threshold:
        RETURN 25.0                  # Apply 25mm of water
    ELSE:
        RETURN 0.0
```

### 3.2 Full Strategy

**Purpose:** Keep the soil near field capacity at all times.

```
FUNCTION strategy_full(day, soil_water, t_max):
    threshold = 100.0 * 0.75         # 75% of field capacity
    
    IF soil_water < threshold:
        RETURN 25.0                  # Apply 25mm of water
    ELSE:
        RETURN 0.0
```

### 3.3 Smart Strategy

**Purpose:** Irrigate before heat waves, otherwise use stress threshold.

```
FUNCTION strategy_smart(day, soil_water, t_max):
    fallback = 100.0 * 0.25          # 25% threshold
    smart_threshold = 100.0 * 0.40   # 40% threshold
    
    IF t_max > 28.0 AND soil_water < smart_threshold:
        RETURN 25.0 * 1.5            # Apply extra water before heat
    ELSE IF soil_water < fallback:
        RETURN 25.0                  # Normal irrigation
    ELSE:
        RETURN 0.0
```

---

## 4. Main Simulation Loop

**Purpose:** Runs the entire 120‑day simulation.

```
FUNCTION run_simulation(strategy_func):
    # Initialise
    soil_water = 100.0 * 0.6         # Start at 60% field capacity
    total_biomass = 0.0
    total_water_used = 0.0
    
    # Loop through each day
    FOR day = 1 TO 120:
        # Get weather
        t_max, t_min, solar = generate_weather(day)
        
        # Apply irrigation
        irrigation = strategy_func(day, soil_water, t_max)
        soil_water += irrigation
        total_water_used += irrigation
        
        # Calculate evapotranspiration
        Kc = crop_coefficient(day)
        PET = reference_ET(solar, t_max, t_min)
        ET_crop = PET * Kc
        stress = water_stress_factor(soil_water)
        ET_actual = ET_crop * stress
        
        # Update soil water
        soil_water -= ET_actual
        IF soil_water < 0:
            soil_water = 0
        
        # Calculate growth
        growth = daily_growth(solar, stress)
        total_biomass += growth
        
        # Senescence (end of season)
        IF day > 105:
            total_biomass *= 0.995
    
    # Convert to kg/ha
    yield = total_biomass * 10.0
    RETURN yield, total_water_used
```

---

## 5. Main Program

**Purpose:** Runs all three strategies and compares results.

```
FUNCTION main():
    strategies = [
        ("Stress", strategy_stress),
        ("Full", strategy_full),
        ("Smart", strategy_smart)
    ]
    
    FOR each strategy in strategies:
        yield, water = run_simulation(strategy)
        efficiency = yield / water
        
        PRINT strategy_name, yield, water, efficiency
    
    # Find best in each category
    best_yield = strategy with highest yield
    best_water = strategy with lowest water
    best_efficiency = strategy with highest efficiency
    
    PRINT "Best Yield:", best_yield
    PRINT "Lowest Water:", best_water
    PRINT "Best Efficiency:", best_efficiency
```