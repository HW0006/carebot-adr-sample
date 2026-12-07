"""Plans robot motion. Reads limits from one place only (constraint C1)."""
import logging

from .limits import load_limits

log = logging.getLogger(__name__)


def plan_move(patient_id: str, target_speed: float) -> float:
    limits = load_limits()
    speed = min(target_speed, limits["max_speed_mps"])
    log.info("Planned move for patient_id=%s at %.2f m/s", patient_id, speed)  # ID, never name (C2)
    return speed
