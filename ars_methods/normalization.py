"""Selected scale transformation from core/properties.py."""

from fractions import Fraction


VALID_NUMERICAL_RESPONSES = range(1, 6)


def normalize_response(response: int) -> Fraction:
    """Normalize one valid numerical response using the theoretical scale."""

    if isinstance(response, bool) or not isinstance(response, int):
        raise ValueError("Numerical response must be an integer from 1 to 5")
    if response not in VALID_NUMERICAL_RESPONSES:
        raise ValueError("Numerical response must be an integer from 1 to 5")
    return Fraction(response - 1, 4)
