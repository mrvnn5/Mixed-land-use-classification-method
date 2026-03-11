from datetime import date

import pytest

from src.timelib.core.period import Period
from src.timelib.services.age_service import calculate_age
from src.timelib.utils.date_utils import add_workdays, days_between, is_weekend

#  days_between


def test_days_between():
    assert days_between(date(2026, 3, 15), date(2026, 3, 10)) == 5
    assert days_between(date(2026, 3, 7), date(2026, 3, 5)) == 2


def test_days_between_invalid():
    with pytest.raises(Exception):
        days_between("2026-03-01", date(2026, 3, 5))


#  add_workdays


def test_add_workdays_simple():
    start = date(2026, 3, 10)  # вторник
    result = add_workdays(start, 3)

    assert result == date(2026, 3, 13)


def test_add_workdays_skip_weekend():
    start = date(2026, 3, 13)  # пятница
    result = add_workdays(start, 3)

    assert result == date(2026, 3, 18)


def test_add_workdays_zero():
    start = date(2026, 3, 10)  # вторник

    assert add_workdays(start, 0) == start


def test_add_workdays_from_weekend():
    start = date(2026, 3, 14)  # суббота
    result = add_workdays(start, 1)

    assert result == date(2026, 3, 16)


#  is_weekend


def test_is_weekend_saturday():
    assert is_weekend(date(2026, 3, 14)) is True


def test_is_weekend_sunday():
    assert is_weekend(date(2026, 3, 15)) is True


def test_is_weekend_weekday():
    assert is_weekend(date(2026, 3, 11)) is False


def test_is_weekend_friday():
    assert is_weekend(date(2026, 3, 13)) is False


def test_is_weekend_invalid_type():
    with pytest.raises(Exception):
        is_weekend("2026-03-14")


#  calculate_age


def test_age_birthday_passed():
    assert calculate_age(date(2000, 2, 5), today=date(2026, 3, 10)) == 26


def test_age_birthday_not_passed():
    assert calculate_age(date(2000, 6, 15), today=date(2026, 3, 10)) == 25


def test_age_birthday_today():
    assert calculate_age(date(2000, 3, 10), today=date(2026, 3, 10)) == 26


def test_age_invalid_type():
    with pytest.raises(Exception):
        calculate_age("2000-01-01", today=date(2026, 3, 10))


#  Period


def test_period_length():
    p = Period(date(2026, 3, 10), date(2026, 3, 15))

    assert p.length_in_days() == 5


def test_period_contains():
    p = Period(date(2026, 3, 10), date(2026, 3, 15))

    assert date(2026, 3, 12) in p
    assert date(2026, 3, 20) not in p
