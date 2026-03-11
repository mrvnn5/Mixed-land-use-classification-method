from datetime import date, datetime, timedelta

from ..exceptions import InvalidDateError
from ..utils.date_utils import days_between


class Period:
    """Represents a period between two dates."""

    def __init__(self, start: date | datetime, end: date | datetime):

        if end < start:
            raise InvalidDateError("end date cannot be earlier than start date")

        self.start = start
        self.end = end

    def length(self) -> timedelta:
        """Return period length as timedelta."""
        return self.end - self.start

    def length_in_days(self) -> int:
        """Return period length in days."""
        return days_between(self.end, self.start)

    def contains(self, d: date | datetime) -> bool:
        """Check if date belongs to period."""
        return self.start <= d <= self.end

    def __contains__(self, d: date | datetime) -> bool:
        return self.contains(d)

    def __repr__(self) -> str:
        return f"Period({self.start} → {self.end})"
