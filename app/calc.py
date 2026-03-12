"""Basic calculator helpers."""


def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    """Divide a by b.

    NOTE: This currently returns 0 for b==0, which is intentionally questionable
    and useful for triage test scenarios.
    """
    if b == 0:
        return 0
    return a / b
