import streamlit as st
import plotly.io as pio

from src.simulation.runner import run_simulation
from src.visualization import plot_comparison, plot_growth

from src.irrigation.threshold_strategy import threshold_strategy as _threshold_strategy
from src.irrigation.scheduled_strategy import scheduled_strategy as _scheduled_strategy
from src.irrigation.smart_strategy import smart_strategy as _smart_strategy


def _strategy_wrapper(base_strategy_func, dose_mm: float, temp_delta_c: float):
    """Wrap a strategy(day, soil_water, t_max) -> irrigation.

    - dose_mm overrides the fixed dose inside the base strategies.
    - temp_delta_c shifts t_max passed into the strategy to model temperature changes.

    Note: base strategies are currently hard-coded with a dose of 25mm, so we
    scale their returned irrigation by (dose_mm / 25).
    """
    base_dose = 25.0
    scale = dose_mm / base_dose

    def wrapped(day: int, soil_water: float, t_max: float):
        adjusted_t_max = t_max + temp_delta_c
        irrigation = float(base_strategy_func(day, soil_water, adjusted_t_max))
        return irrigation * scale

    return wrapped


def _run_all_strategies(temp_delta_c: float, dose_mm: float):
    """Return results list and history dict for (Stress, Full, Smart)."""
    stress_func = _strategy_wrapper(_threshold_strategy, dose_mm=dose_mm, temp_delta_c=temp_delta_c)
    full_func = _strategy_wrapper(_scheduled_strategy, dose_mm=dose_mm, temp_delta_c=temp_delta_c)
    smart_func = _strategy_wrapper(_smart_strategy, dose_mm=dose_mm, temp_delta_c=temp_delta_c)

    stress_yield, stress_water, stress_history = run_simulation(stress_func)
    full_yield, full_water, full_history = run_simulation(full_func)
    smart_yield, smart_water, smart_history = run_simulation(smart_func)

    results = [
        ("Stress", stress_yield, stress_water, (stress_yield / stress_water) if stress_water else 0.0),
        ("Full", full_yield, full_water, (full_yield / full_water) if full_water else 0.0),
        ("Smart", smart_yield, smart_water, (smart_yield / smart_water) if smart_water else 0.0),
    ]

    history_dict = {
        "Stress": stress_history,
        "Full": full_history,
        "Smart": smart_history,
    }

    metrics = {
        "Stress": (stress_yield, stress_water),
        "Full": (full_yield, full_water),
        "Smart": (smart_yield, smart_water),
    }

    return results, history_dict, metrics


st.set_page_config(page_title="Crop Simulation Dashboard", layout="wide")

st.title("Crop Simulation Dashboard")

col_a, col_b = st.columns(2)
with col_a:
    temp_c = st.slider("Temperature (°C delta)", min_value=0, max_value=4, value=2, step=1)
with col_b:
    dose_mm = st.slider("Irrigation dose (mm)", min_value=5, max_value=100, value=25, step=5)

st.divider()

btn_col1, btn_col2, btn_col3 = st.columns(3)
run_stress = btn_col1.button("Run Stress", type="primary")
run_full = btn_col2.button("Run Full", type="primary")
run_smart = btn_col3.button("Run Smart", type="primary")

selected = None
if run_stress:
    selected = "Stress"
elif run_full:
    selected = "Full"
elif run_smart:
    selected = "Smart"

if selected is not None:
    with st.spinner(f"Running simulation for {selected} (temp Δ={temp_c}°C, dose={dose_mm}mm)..."):
        results, history_dict, metrics = _run_all_strategies(temp_delta_c=temp_c, dose_mm=dose_mm)

    selected_yield, selected_water = metrics[selected]
    selected_eff = selected_yield / selected_water if selected_water else 0.0

    # Big numbers
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Yield (kg/ha)", f"{selected_yield:,.2f}")
    with m2:
        st.metric("Water (mm)", f"{selected_water:,.2f}")
    with m3:
        st.metric("Efficiency (kg/mm)", f"{selected_eff:,.4f}")

    # Charts
    left, right = st.columns([1, 1.2])
    with left:
        fig_growth = plot_growth(history_dict[selected], selected)
        st.plotly_chart(fig_growth, use_container_width=True)
    with right:
        fig_comp = plot_comparison(results)
        st.plotly_chart(fig_comp, use_container_width=True)

st.caption("Charts are generated with Plotly from src/visualization.py.")

