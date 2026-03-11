from datetime import date

from ..exceptions import FutureBirthDateError, InvalidDateError


def calculate_age(birth_date: date, today: date = date.today()) -> int:
    """Calculate age in full years."""

    if not isinstance(birth_date, date):
        raise InvalidDateError("birth_date must be date")

    if birth_date > today:
        raise FutureBirthDateError("birth_date cannot be in the future")

    return (
        today.year
        - birth_date.year
        - ((birth_date.month, birth_date.day) > (today.month, today.day))
    )
