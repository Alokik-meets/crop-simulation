"""Crop growth model.

Models crop development stages, biomass accumulation, and yield formation
as a function of accumulated growing degree days and water stress.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class GrowthStage:
    """A single phenological growth stage."""

    name: str
    duration_days: int


@dataclass
class GrowthModel:
    """Tracks crop growth progress and biomass accumulation over time.

    Attributes:
        stages: Ordered list of growth stages defining the crop's lifecycle.
        current_stage_index: Index into `stages` for the current stage.
        days_in_stage: Number of days elapsed in the current stage.
        biomass_kg_per_ha: Accumulated above-ground biomass.
        cumulative_stress_days: Count of days the crop experienced water stress.
    """

    stages: List[GrowthStage] = field(default_factory=list)
    current_stage_index: int = 0
    days_in_stage: int = 0
    biomass_kg_per_ha: float = 0.0
    cumulative_stress_days: int = 0

    def current_stage(self) -> GrowthStage:
        """Return the current growth stage."""
        return self.stages[self.current_stage_index]

    def advance_day(self, water_stressed: bool, growth_rate_kg_per_ha: float = 0.0) -> None:
        """Advance the growth model by one simulated day.

        Args:
            water_stressed: Whether the crop experienced water stress today.
            growth_rate_kg_per_ha: Potential biomass growth for the day, to be
                reduced if the crop is water stressed.
        """
        # TODO: Reduce growth_rate_kg_per_ha under stress, accumulate biomass,
        # increment days_in_stage, and transition to the next stage when
        # duration_days is reached.
        raise NotImplementedError

    def is_complete(self) -> bool:
        """Return True if the crop has passed through all growth stages."""
        return self.current_stage_index >= len(self.stages)
