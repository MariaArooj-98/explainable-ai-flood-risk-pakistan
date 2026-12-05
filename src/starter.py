from math import isfinite


def antecedent_rainfall(daily_mm, window):
    """For each day, sum the previous window days. Missing history is None."""
    if window < 1:
        raise ValueError("Window must be positive")
    values = list(daily_mm)
    if any(value is not None and (not isfinite(value) or value < 0) for value in values):
        raise ValueError("Rainfall must be finite and nonnegative")
    result = []
    for index in range(len(values)):
        previous = values[max(0, index - window):index]
        complete = len(previous) == window and None not in previous
        result.append(sum(previous) if complete else None)
    return result
