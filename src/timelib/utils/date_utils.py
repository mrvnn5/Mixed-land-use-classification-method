import calendar
from datetime import date, datetime, timedelta

from ..exceptions import InvalidDateError


def days_between(date1: date | datetime, date2: date | datetime) -> int:
    """Return absolute number of days between two dates."""

    if not isinstance(date1, (date, datetime)) or not isinstance(
        date2, (date, datetime)
    ):
        raise InvalidDateError("date1 and date2 must be date or datetime")

    date1 = date1.date() if isinstance(date1, datetime) else date1
    date2 = date2.date() if isinstance(date2, datetime) else date2

    diff = date2 - date1
    return abs(diff.days)


def is_weekend(d: date) -> bool:
    """Return True if date is weekend."""

    if not isinstance(d, date):
        raise InvalidDateError("d must be date")

    return d.isoweekday() >= 6


def add_workdays(d: date, n: int) -> date:
    """Add N working days to date."""

    if not isinstance(d, date):
        raise InvalidDateError("d must be date")

    added_days = 0

    while added_days < n:
        d += timedelta(days=1)

        if not is_weekend(d):
            added_days += 1

    return d


def end_of_month(d: date) -> date:
    """Return the last day of the month for a given date."""

    if not isinstance(d, date):
        raise InvalidDateError("d must be date")

    last_day = calendar.monthrange(d.year, d.month)[1]

    return date(d.year, d.month, last_day)


def is_leap_year(year: int) -> bool:
    """Check if year is leap."""

    if not isinstance(year, int):
        raise InvalidDateError("year must be int")

    return calendar.isleap(year)
