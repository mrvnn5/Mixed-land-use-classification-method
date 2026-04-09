class TimelibError(Exception):
    """Base exception for timelib."""


class InvalidDateError(TimelibError):
    """Raised when invalid date type is passed."""


class FutureBirthDateError(TimelibError):
    """Raised when birth date is in the future."""
