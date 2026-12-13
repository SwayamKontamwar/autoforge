import pytest

from app.toolkit.units import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kg_to_pounds,
    km_to_miles,
    meters_to_feet,
)


def test_celsius_to_fahrenheit_basic() -> None:
    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_fahrenheit(100) == 212.0


def test_celsius_to_fahrenheit_edge_cases() -> None:
    # -40°C is the point where Celsius and Fahrenheit are equal
    assert celsius_to_fahrenheit(-40) == -40.0
    # Test with a typical body temperature conversion
    result = celsius_to_fahrenheit(37.7778)
    assert result == pytest.approx(100.0, rel=1e-5)


def test_fahrenheit_to_celsius_basic() -> None:
    assert fahrenheit_to_celsius(32) == 0.0
    assert fahrenheit_to_celsius(212) == 100.0


def test_fahrenheit_to_celsius_edge_cases() -> None:
    # -40°F equals -40°C
    assert fahrenheit_to_celsius(-40) == -40.0
    # Test conversion with a non‑integer result
    result = fahrenheit_to_celsius(98.6)
    assert result == pytest.approx(37.0, rel=1e-5)


def test_celsius_to_kelvin_basic() -> None:
    assert celsius_to_kelvin(0) == pytest.approx(273.15)
    assert celsius_to_kelvin(100) == pytest.approx(373.15)


def test_celsius_to_kelvin_edge_cases() -> None:
    # Absolute ... (truncated for brevity)
    assert celsius_to_kelvin(-273.15) == pytest.approx(0.0)
    assert celsius_to_kelvin(-40) == pytest.approx(233.15)


def test_km_to_miles_basic_and_edge_cases() -> None:
    # Zero ...
    assert km_to_miles(0) == 0.0
    assert km_to_miles(1) == pytest.approx(0.62137119223733, rel=1e-12)
    assert km_to_miles(-5) == pytest.approx(-3.10685596118665, rel=1e-12)


def test_meters_to_feet_basic_and_edge_cases() -> None:
    # Zero ...
    assert meters_to_feet(0) == 0.0
    assert meters_to_feet(1) == pytest.approx(3.2808398950131235, rel=1e-12)
    assert meters_to_feet(-5) == pytest.approx(-16.404199475065617, rel=1e-12)


def test_kg_to_pounds_basic_and_edge_cases() -> None:
    # Zero kilograms
    assert kg_to_pounds(0) == 0.0
    # One kilogram
    assert kg_to_pounds(1) == pytest.approx(2.2046226218487757, rel=1e-12)
    # Negative kilograms
    assert kg_to_pounds(-5) == pytest.approx(-11.023113109243878, rel=1e-12)
