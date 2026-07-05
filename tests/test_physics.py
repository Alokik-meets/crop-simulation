"""Unit tests for the physics engine subpackage (soil, weather, growth, engine)."""

import pytest

from physics.soil import SoilModel
from physics.growth import GrowthModel, GrowthStage


class TestSoilModel:
    def test_available_water_never_negative(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.10)
        assert soil.available_water() == 0.0

    def test_available_water_normal_case(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.25)
        assert soil.available_water() == pytest.approx(0.10)

    def test_is_stressed_at_wilting_point(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.15)
        assert soil.is_stressed() is True

    def test_is_stressed_at_field_capacity(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.40)
        assert soil.is_stressed() is False

    @pytest.mark.skip(reason="apply_water not yet implemented")
    def test_apply_water_caps_at_field_capacity(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.38)
        soil.apply_water(100.0)
        assert soil.current_moisture <= soil.field_capacity

    @pytest.mark.skip(reason="apply_evapotranspiration not yet implemented")
    def test_apply_et_floors_at_wilting_point(self):
        soil = SoilModel(field_capacity=0.40, wilting_point=0.15, current_moisture=0.16)
        soil.apply_evapotranspiration(50.0)
        assert soil.current_moisture >= soil.wilting_point


class TestGrowthModel:
    def test_current_stage_returns_first_stage(self):
        stages = [GrowthStage(name="initial", duration_days=10)]
        growth = GrowthModel(stages=stages)
        assert growth.current_stage().name == "initial"

    def test_is_complete_false_initially(self):
        stages = [GrowthStage(name="initial", duration_days=10)]
        growth = GrowthModel(stages=stages)
        assert growth.is_complete() is False

    @pytest.mark.skip(reason="advance_day not yet implemented")
    def test_advance_day_accumulates_biomass(self):
        stages = [GrowthStage(name="initial", duration_days=10)]
        growth = GrowthModel(stages=stages)
        growth.advance_day(water_stressed=False, growth_rate_kg_per_ha=50.0)
        assert growth.biomass_kg_per_ha > 0
