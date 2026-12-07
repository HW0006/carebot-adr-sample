"""Billing writes charges with raw SQL so auditors can see exact queries (constraint C3)."""

INSERT_CHARGE = """
INSERT INTO charges (patient_id, robot_id, minutes, amount_cents)
VALUES (%s, %s, %s, %s)
"""


def record_charge(cursor, patient_id: str, robot_id: str, minutes: int, amount_cents: int) -> None:
    cursor.execute(INSERT_CHARGE, (patient_id, robot_id, minutes, amount_cents))
