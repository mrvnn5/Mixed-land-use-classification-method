from datetime import date

from ..utils.date_utils import add_workdays


def calculate_deadline(start: date, duration: int) -> date:
    """Calculate deadline based on working days."""
    return add_workdays(start, duration)
