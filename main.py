"""
Main entry point for the crop simulation.
Run this file to test all three irrigation strategies.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.simulation.runner import run_simulation
from src.irrigation.threshold_strategy import threshold_strategy as strategy_stress
from src.irrigation.scheduled_strategy import scheduled_strategy as strategy_full
from src.irrigation.smart_strategy import smart_strategy as strategy_smart
from src.visualization import save_figures

def main():
    print("🌾 Physics-Driven Virtual Crop Simulation")
    print("Climate Scenario: +2°C Warming")
    print("-" * 50)

    strategies = [
        ("Stress", strategy_stress),
        ("Full", strategy_full),
        ("Smart", strategy_smart),
    ]

    results = []
    history_dict = {}
    
    for name, strategy in strategies:
        try:
            yield_val, water_val, history = run_simulation(strategy)
            efficiency = yield_val / water_val if water_val > 0 else 0
            results.append((name, yield_val, water_val, efficiency))
            history_dict[name] = history
            print(f"{name}:")
            print(f"  Yield: {yield_val:.2f} kg/ha")
            print(f"  Water: {water_val:.2f} mm")
            print(f"  Efficiency: {efficiency:.2f} kg/mm")
            print()
        except Exception as e:
            print(f"❌ {name} failed: {e}")
            print()

    if results:
        print("-" * 50)
        print("FINAL COMPARISON")
        print("-" * 50)

        best_yield = max(results, key=lambda x: x[1])
        best_water = min(results, key=lambda x: x[2])
        best_eff = max(results, key=lambda x: x[3])

        print(f"🏆 Best Yield: {best_yield[0]} ({best_yield[1]:.2f} kg/ha)")
        print(f"💧 Lowest Water: {best_water[0]} ({best_water[2]:.2f} mm)")
        print(f"⚡ Best Efficiency: {best_eff[0]} ({best_eff[3]:.2f} kg/mm)")
        
        print("\n" + "-" * 50)
        print("📊 Generating visualizations...")
        save_figures(results, history_dict)

if __name__ == "__main__":
    main()