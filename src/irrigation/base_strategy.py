"""Base interface for irrigation strategies."""

from abc import ABC, abstractmethod
from datetime import date

from ..physics.soil import SoilModel


class IrrigationStrategy(ABC):
    """Abstract base class defining the irrigation strategy interface.

    Concrete strategies decide how much water (in mm) to apply on a given
    day, based on the current soil state and simulation context.
    """

    @abstractmethod
    def decide_irrigation(self, day: date, soil: SoilModel) -> float:
        """Decide how much irrigation water to apply today.

        Args:
            day: The current simulation date.
            soil: The current soil model state.

        Returns:
            Depth of irrigation water to apply, in millimeters.
        """
        raise NotImplementedError
