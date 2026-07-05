"""Simulation configuration loading and validation."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import yaml


@dataclass
class SimulationConfig:
    """Typed wrapper around the raw configuration dictionary.

    Attributes:
        raw: The full configuration as a nested dictionary, as loaded from YAML.
    """

    raw: Dict[str, Any]

    @classmethod
    def from_yaml(cls, path: str | Path) -> "SimulationConfig":
        """Load a SimulationConfig from a YAML file.

        Args:
            path: Path to the YAML configuration file.
        """
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return cls(raw=data)

    def get(self, *keys: str, default: Any = None) -> Any:
        """Safely retrieve a nested config value.

        Args:
            *keys: Sequence of nested dictionary keys, e.g. get("irrigation", "strategy").
            default: Value to return if the path does not exist.
        """
        node: Any = self.raw
        for key in keys:
            if not isinstance(node, dict) or key not in node:
                return default
            node = node[key]
        return node
