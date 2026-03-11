from datetime import date

from ..core.period import Period
from ..utils.date_utils import days_between


def project_duration(start: date, end: date) -> int:
    """Return project duration in days."""
    return days_between(start, end)


def project_period(start: date, end: date) -> Period:
    """Return project period object."""
    return Period(start, end)
