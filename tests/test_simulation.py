"""Unit tests for the simulation subpackage (config, state, runner)."""

import pytest
from pathlib import Path

from simulation.config import SimulationConfig
from simulation.state import SimulationState
from physics.engine import StepResult

import datetime

CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "default_config.yaml"


class TestSimulationConfig:
    def test_from_yaml_loads_file(self):
        config = SimulationConfig.from_yaml(CONFIG_PATH)
        assert config.raw is not None

    def test_get_nested_value(self):
        config = SimulationConfig.from_yaml(CONFIG_PATH)
        strategy = config.get("irrigation", "strategy")
        assert strategy in ("threshold", "scheduled", "smart")

    def test_get_missing_key_returns_default(self):
        config = SimulationConfig.from_yaml(CONFIG_PATH)
        value = config.get("nonexistent", "key", default="fallback")
        assert value == "fallback"


class TestSimulationState:
    def test_record_updates_totals(self):
        state = SimulationState()
        result = StepResult(
            day=datetime.date(2024, 4, 1),
            soil_moisture=0.30,
            precipitation_mm=5.0,
            irrigation_mm=10.0,
            et_mm=3.0,
            water_stressed=False,
            biomass_kg_per_ha=100.0,
        )
        state.record(result)
        assert state.total_irrigation_mm == 10.0
        assert state.total_precipitation_mm == 5.0
        assert state.final_biomass_kg_per_ha() == 100.0

    def test_stress_days_counts_correctly(self):
        state = SimulationState()
        for stressed in [True, False, True]:
            result = StepResult(
                day=datetime.date(2024, 4, 1),
                soil_moisture=0.20,
                precipitation_mm=0.0,
                irrigation_mm=0.0,
                et_mm=2.0,
                water_stressed=stressed,
                biomass_kg_per_ha=50.0,
            )
            state.record(result)
        assert state.stress_days() == 2

    def test_final_biomass_zero_when_empty(self):
        state = SimulationState()
        assert state.final_biomass_kg_per_ha() == 0.0
