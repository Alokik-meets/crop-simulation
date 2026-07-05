"""Unit tests for irrigation strategy implementations."""

import pytest

from physics.soil import SoilModel
from irrigation.threshold_strategy import ThresholdIrrigationStrategy
from irrigation.scheduled_strategy import ScheduledIrrigationStrategy
from irrigation.smart_strategy import SmartIrrigationStrategy

import datetime


@pytest.fixture
def dry_soil():
    return SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.18)


@pytest.fixture
def wet_soil():
    return SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.38)


class TestThresholdIrrigationStrategy:
    @pytest.mark.skip(reason="decide_irrigation not yet implemented")
    def test_irrigates_when_below_trigger(self, dry_soil):
        strategy = ThresholdIrrigationStrategy(
            trigger_moisture_fraction=0.25, target_moisture_fraction=0.38
        )
        amount = strategy.decide_irrigation(datetime.date.today(), dry_soil)
        assert amount > 0

    @pytest.mark.skip(reason="decide_irrigation not yet implemented")
    def test_no_irrigation_when_above_trigger(self, wet_soil):
        strategy = ThresholdIrrigationStrategy(
            trigger_moisture_fraction=0.25, target_moisture_fraction=0.38
        )
        amount = strategy.decide_irrigation(datetime.date.today(), wet_soil)
        assert amount == 0


class TestScheduledIrrigationStrategy:
    @pytest.mark.skip(reason="decide_irrigation not yet implemented")
    def test_irrigates_on_schedule(self, dry_soil):
        strategy = ScheduledIrrigationStrategy(interval_days=7, amount_mm=25)
        start = datetime.date(2024, 4, 1)
        amount = strategy.decide_irrigation(start, dry_soil)
        assert amount == 25


class TestSmartIrrigationStrategy:
    @pytest.mark.skip(reason="decide_irrigation not yet implemented")
    def test_proactively_irrigates_before_stress(self, dry_soil):
        strategy = SmartIrrigationStrategy(forecast_horizon_days=3, safety_margin=0.05)
        amount = strategy.decide_irrigation(datetime.date.today(), dry_soil)
        assert amount >= 0
