"""Utility functions for unit conversions."""


# Temperature conversions
def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9.0 / 5.0 + 32.0


def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32.0) * 5.0 / 9.0


def celsius_to_kelvin(c: float) -> float:
    """Convert Celsius to Kelvin."""
    return c + 273.15


# Distance conversions
def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    return km * 0.62137119223733


def meters_to_feet(m: float) -> float:
    """Convert metres to feet."""
    return m * 3.2808398950131235


# Mass conversions
def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds (avoirdupois)."""
    # 1 kilogram = 2.2046226218487757 pounds
    return kg * 2.2046226218487757
