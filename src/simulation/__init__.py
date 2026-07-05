"""
Simulation module – exports the main simulation runner.
"""

# Import the function directly from runner.py
from .runner import run_simulation

# If you need the class-based version, uncomment this later
# from .runner import SimulationRunner

__all__ = ['run_simulation']