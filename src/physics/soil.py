"""Soil water balance model.

Tracks soil moisture over time based on inflows (rainfall, irrigation)
and outflows (evapotranspiration, drainage, runoff).
"""

from dataclasses import dataclass


@dataclass
class SoilModel:
    """Represents the soil water balance for a field.

    Attributes:
        field_capacity: Soil moisture fraction at field capacity (0-1).
        wilting_point: Soil moisture fraction at permanent wilting point (0-1).
        current_moisture: Current volumetric soil moisture fraction (0-1).
        root_depth_cm: Effective root depth in centimeters.
    """

    field_capacity: float
    wilting_point: float
    current_moisture: float
    root_depth_cm: float = 30.0

    def available_water(self) -> float:
        """Return plant-available water as a fraction (0-1)."""
        return max(0.0, self.current_moisture - self.wilting_point)

    def apply_water(self, amount_mm: float) -> None:
        """Add water (rainfall or irrigation) to the soil profile.

        Args:
            amount_mm: Depth of water applied, in millimeters.
        """
        # TODO: Convert mm depth to moisture fraction change based on root depth,
        # cap at field capacity, and account for drainage/runoff losses.
        raise NotImplementedError

    def apply_evapotranspiration(self, et_mm: float) -> None:
        """Remove water from the soil due to evapotranspiration.

        Args:
            et_mm: Evapotranspiration depth, in millimeters.
        """
        # TODO: Convert mm depth to moisture fraction change and floor at wilting point.
        raise NotImplementedError

    def is_stressed(self, stress_threshold: float = 0.5) -> bool:
        """Determine whether the crop is under water stress.

        Args:
            stress_threshold: Fraction of available water capacity below which
                the crop is considered stressed.
        """
        capacity_range = self.field_capacity - self.wilting_point
        if capacity_range <= 0:
            return False
        return (self.available_water() / capacity_range) < stress_threshold
