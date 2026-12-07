"""Loads safety limits from config/safety_limits.yaml (constraint C1)."""
from pathlib import Path

_CONFIG = Path(__file__).resolve().parents[2] / "config" / "safety_limits.yaml"


def load_limits() -> dict:
    limits = {}
    for line in _CONFIG.read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" in line:
            key, value = line.split(":", 1)
            limits[key.strip()] = float(value)
    return limits
