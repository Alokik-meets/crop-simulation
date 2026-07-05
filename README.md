# Crop Simulation

A Python-based crop growth simulation featuring:
- A **physics engine** modeling soil moisture, weather, and plant growth dynamics
- Pluggable **irrigation strategies** (threshold-based, scheduled, and smart/adaptive)
- A **simulation runner** that ties everything together and produces metrics/reports

## Project Structure

```
crop_simulation/
├── README.md
├── requirements.txt
├── setup.py
├── .gitignore
├── pytest.ini
├── config/
│   └── default_config.yaml
├── src/
│   ├── run_simulation.py            # CLI entry point
│   └── crop_simulation/
│       ├── __init__.py
│       ├── physics/
│       │   ├── __init__.py
│       │   ├── engine.py
│       │   ├── soil.py
│       │   ├── weather.py
│       │   └── growth.py
│       ├── irrigation/
│       │   ├── __init__.py
│       │   ├── base_strategy.py
│       │   ├── threshold_strategy.py
│       │   ├── scheduled_strategy.py
│       │   └── smart_strategy.py
│       ├── simulation/
│       │   ├── __init__.py
│       │   ├── runner.py
│       │   ├── config.py
│       │   └── state.py
│       └── utils/
│           ├── __init__.py
│           ├── logger.py
│           └── metrics.py
├── tests/
│   ├── __init__.py
│   ├── test_physics.py
│   ├── test_irrigation.py
│   └── test_simulation.py
└── data/
    ├── README.md
    ├── sample_field.json
    └── weather/
        └── sample_weather.csv
```

## Getting Started

```bash
pip install -r requirements.txt
python src/run_simulation.py
```

## Modules Overview

- **physics/**: Core simulation physics — soil water balance, weather generation/ingestion, and crop growth models.
- **irrigation/**: Strategy pattern implementations for different irrigation decision policies.
- **simulation/**: Orchestrates the simulation loop, configuration loading, and state tracking.
- **utils/**: Shared logging and metrics/reporting helpers.
- **tests/**: Unit tests for each module.
- **src/run_simulation.py**: Entry-point script for running simulations.
- **config/**: YAML configuration files defining default simulation parameters.
- **data/**: Sample input data (field/crop definitions and weather data files).
