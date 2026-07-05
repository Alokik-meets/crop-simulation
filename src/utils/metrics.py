"""Metrics and reporting helpers for summarizing simulation results."""

from typing import Any, Dict

from ..simulation.state import SimulationState


def summarize_results(state: SimulationState) -> Dict[str, Any]:
    """Produce a summary dictionary of key simulation metrics.

    Args:
        state: The completed SimulationState to summarize.

    Returns:
        A dictionary containing water use efficiency and stress metrics.
    """
    total_days = len(state.history)
    stress_days = state.stress_days()
    final_biomass = state.final_biomass_kg_per_ha()
    total_water_mm = state.total_irrigation_mm + state.total_precipitation_mm

    water_use_efficiency = (
        final_biomass / total_water_mm if total_water_mm > 0 else 0.0
    )

    return {
        "total_days": total_days,
        "stress_days": stress_days,
        "stress_fraction": (stress_days / total_days) if total_days > 0 else 0.0,
        "total_irrigation_mm": state.total_irrigation_mm,
        "total_precipitation_mm": state.total_precipitation_mm,
        "final_biomass_kg_per_ha": final_biomass,
        "water_use_efficiency_kg_per_mm": water_use_efficiency,
    }
