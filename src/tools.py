import statistics


def calculate_mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of numerical values."""

    if not values:
        raise ValueError("Values cannot be empty")

    return statistics.mean(values)


def calculate_std(values: list[float]) -> float:
    """Calculate the sample standard deviation."""

    if len(values) < 2:
        raise ValueError("At least two values are required")

    return statistics.stdev(values)


def calculate_percentage(
    value: float,
    total: float
) -> float:
    """Calculate value as a percentage of total."""

    if total == 0:
        raise ValueError("Total cannot be zero")

    return (value / total) * 100