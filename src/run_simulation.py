#!/usr/bin/env python
"""CLI script to run a crop simulation using the default (or a custom) config.

Usage:
    python src/run_simulation.py [--config path/to/config.yaml]
    python src/run_simulation.py --weather-csv data/weather/sample_weather.csv
"""

import argparse
import sys
from pathlib import Path

# Allow running this script directly without installing the package.
# This script lives in src/, alongside the crop_simulation package, so
# src/ itself just needs to be importable.
SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from simulation.config import SimulationConfig
from simulation.runner import SimulationRunner
from utils.logger import get_logger
from utils.metrics import summarize_results

logger = get_logger(__name__)

# Project root is one level up from src/
PROJECT_ROOT = SRC_DIR.parent
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "config" / "default_config.yaml"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a crop simulation.")
    parser.add_argument(
        "--config",
        type=str,
        default=str(DEFAULT_CONFIG_PATH),
        help="Path to a YAML simulation configuration file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    logger.info("Loading configuration from %s", args.config)
    config = SimulationConfig.from_yaml(args.config)

    runner = SimulationRunner(config)
    logger.info("Running simulation...")
    state = runner.run()

    summary = summarize_results(state)
    logger.info("Simulation summary:")
    for key, value in summary.items():
        logger.info("  %s: %s", key, value)


if __name__ == "__main__":
    main()
