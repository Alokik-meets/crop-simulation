"""Physics engine: orchestrates soil, weather, and growth models for one time step."""

from dataclasses import dataclass
from datetime import date

from .soil import SoilModel
from .weather import WeatherModel
from .growth import GrowthModel


@dataclass
class StepResult:
    """Result of advancing the physics engine by one day."""

    day: date
    soil_moisture: float
    precipitation_mm: float
    irrigation_mm: float
    et_mm: float
    water_stressed: bool
    biomass_kg_per_ha: float


class PhysicsEngine:
    """Couples soil water balance, weather, and crop growth for daily simulation steps."""

    def __init__(self, soil: SoilModel, weather: WeatherModel, growth: GrowthModel):
        self.soil = soil
        self.weather = weather
        self.growth = growth

    def step(self, day: date, irrigation_mm: float = 0.0) -> StepResult:
        """Advance the simulation by one day given an irrigation decision.

        Args:
            day: The calendar date being simulated.
            irrigation_mm: Depth of irrigation water applied today, in mm.

        Returns:
            A StepResult summarizing the day's state.
        """
        # TODO:
        # 1. Fetch today's weather via self.weather.get_weather(day)
        # 2. Apply precipitation + irrigation to self.soil
        # 3. Apply evapotranspiration to self.soil
        # 4. Determine water stress via self.soil.is_stressed()
        # 5. Advance self.growth with the stress flag
        # 6. Return a populated StepResult
        raise NotImplementedError
