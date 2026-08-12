"""
server.py

Flask API server for the crop simulation project.
Exposes a /run endpoint that runs a given irrigation strategy
and returns yield, water usage, and biomass history as JSON.
"""

import sys
import os
import traceback
import inspect
from functools import partial

from flask import Flask, request, jsonify

# --- Make sure src/ is importable ---
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from simulation.runner import run_simulation
from irrigation.threshold_strategy import threshold_strategy
from irrigation.scheduled_strategy import scheduled_strategy
from irrigation.smart_strategy import smart_strategy

app = Flask(__name__)

# --- CORS: allow the 3D frontend (on a different port) to call this API ---
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


# Map query string values to actual strategy functions
STRATEGY_MAP = {
    "stress": threshold_strategy,
    "full": scheduled_strategy,
    "smart": smart_strategy,
}


def build_strategy_func(base_func, warming=None, dose=None):
    """
    Wraps a strategy function with extra parameters (warming, dose) if the
    underlying function supports them. Uses functools.partial so the result
    still matches the (day, soil_water, t_max) signature expected by
    run_simulation.
    """
    sig = inspect.signature(base_func)
    extra_kwargs = {}

    if warming is not None and "warming" in sig.parameters:
        extra_kwargs["warming"] = warming
    if dose is not None and "dose" in sig.parameters:
        extra_kwargs["dose"] = dose

    if extra_kwargs:
        return partial(base_func, **extra_kwargs)
    return base_func


def call_run_simulation(strategy_func, warming=None):
    """
    Calls run_simulation, passing `warming` through as a top-level kwarg
    if run_simulation itself accepts it (e.g. to adjust t_max generation).
    Falls back to calling without it if not supported.
    """
    sig = inspect.signature(run_simulation)
    if warming is not None and "warming" in sig.parameters:
        return run_simulation(strategy_func, warming=warming)
    return run_simulation(strategy_func)


@app.route("/run", methods=["GET", "OPTIONS"])
def run():
    # Handle CORS preflight
    if request.method == "OPTIONS":
        return "", 204

    strategy_name = request.args.get("strategy", "").strip().lower()

    if strategy_name not in STRATEGY_MAP:
        return jsonify({
            "error": f"Invalid strategy '{strategy_name}'. "
                     f"Must be one of: {', '.join(STRATEGY_MAP.keys())}"
        }), 400

    # Parse optional numeric parameters
    try:
        warming = request.args.get("warming", type=float)
        dose = request.args.get("dose", type=float)
    except (TypeError, ValueError):
        return jsonify({"error": "warming and dose must be numeric"}), 400

    # Validate that parsing didn't silently fail on a malformed value
    if request.args.get("warming") is not None and warming is None:
        return jsonify({"error": "Invalid 'warming' value"}), 400
    if request.args.get("dose") is not None and dose is None:
        return jsonify({"error": "Invalid 'dose' value"}), 400

    try:
        base_func = STRATEGY_MAP[strategy_name]
        strategy_func = build_strategy_func(base_func, warming=warming, dose=dose)

        yield_value, water_value, history = call_run_simulation(
            strategy_func, warming=warming
        )

        return jsonify({
            "yield": round(float(yield_value), 2),
            "water": round(float(water_value), 2),
            "history": [float(v) for v in history],
        })

    except Exception as e:
        # Log full traceback server-side for debugging
        traceback.print_exc()
        return jsonify({
            "error": "Simulation failed",
            "details": str(e),
        }), 500


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({
        "status": "ok",
        "endpoints": {
            "/run": "GET, params: strategy=[stress|full|smart], warming=<float>, dose=<float>"
        }
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)