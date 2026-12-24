"""Reusable utility functions for small Python programs."""


def calculate_percentage(part, whole):
    """Return part as a percentage of whole."""
    if whole == 0:
        raise ValueError("The whole cannot be zero.")
    return (part / whole) * 100


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def check_grade(mark):
    """Return a simple letter grade for a mark out of 100."""
    if not 0 <= mark <= 100:
        return "Invalid mark (enter a value from 0 to 100)."
    if mark >= 80:
        return "A+"
    elif mark >= 70:
        return "A"
    elif mark >= 60:
        return "A-"
    elif mark >= 50:
        return "B"
    elif mark >= 40:
        return "C"
    elif mark >= 33:
        return "D"
    else:
        return "F"


def calculate_rectangle_area(length, width):
    """Return the area of a rectangle."""
    if length < 0 or width < 0:
        raise ValueError("Length and width cannot be negative.")
    return length * width
