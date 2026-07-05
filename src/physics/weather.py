"""Weather data generation and ingestion.

Supports synthetic weather generation for testing, or loading historical
weather data from a CSV file for realistic simulations.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class DailyWeather:
    """A single day's weather observation."""

    day: date
    temperature_c: float
    precipitation_mm: float
    reference_et_mm: float
    solar_radiation_mj: Optional[float] = None


class WeatherModel:
    """Provides daily weather data to the simulation.

    Can be backed by synthetic generation or a CSV data source.
    """

    def __init__(self, source: str = "synthetic", csv_path: Optional[str] = None, seed: int = 42):
        self.source = source
        self.csv_path = csv_path
        self.seed = seed
        self._data: list[DailyWeather] = []
        # TODO: If source == "csv", load and parse csv_path into self._data.
        # TODO: If source == "synthetic", prepare a random generator seeded with self.seed.

    def get_weather(self, day: date) -> DailyWeather:
        """Return the weather observation for a given day.

        Args:
            day: The calendar date to fetch weather for.
        """
        # TODO: Look up from self._data if loaded from CSV, else generate
        # synthetically using seasonal sinusoidal patterns + noise.
        raise NotImplementedError
