"""Simulation state tracking.

Accumulates the day-by-day history of the simulation for later analysis,
reporting, and plotting.
"""

from dataclasses import dataclass, field
from typing import List

from ..physics.engine import StepResult


@dataclass
class SimulationState:
    """Holds the running history of a simulation.

    Attributes:
        history: List of per-day StepResult records in chronological order.
        total_irrigation_mm: Running total of irrigation water applied.
        total_precipitation_mm: Running total of natural precipitation.
    """

    history: List[StepResult] = field(default_factory=list)
    total_irrigation_mm: float = 0.0
    total_precipitation_mm: float = 0.0

    def record(self, result: StepResult) -> None:
        """Append a day's StepResult to the history and update running totals."""
        self.history.append(result)
        self.total_irrigation_mm += result.irrigation_mm
        self.total_precipitation_mm += result.precipitation_mm

    def stress_days(self) -> int:
        """Return the number of days the crop experienced water stress."""
        return sum(1 for r in self.history if r.water_stressed)

    def final_biomass_kg_per_ha(self) -> float:
        """Return the final biomass value recorded, or 0.0 if no history."""
        return self.history[-1].biomass_kg_per_ha if self.history else 0.0
