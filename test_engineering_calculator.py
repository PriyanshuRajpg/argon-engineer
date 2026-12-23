import pytest

from engineering_calculator import (
    calculate_beam_stress,
    calculate_electrical_power,
    calculate_foundation_pressure,
    calculate_gear_ratio,
)

from argon_calculation_bridge import calculate


def test_beam_stress():
    assert calculate_beam_stress(1000, 2, 0.1, 0.2) == pytest.approx(750000)


def test_electrical_power():
    assert calculate_electrical_power(220, 5) == 1100


def test_foundation_pressure():
    assert calculate_foundation_pressure(10000, 2) == 5000


def test_gear_ratio():
    assert calculate_gear_ratio(20, 60) == 3


def test_invalid_foundation():
    with pytest.raises(ValueError):
        calculate_foundation_pressure(10000, 0)


def test_invalid_gear():
    with pytest.raises(ValueError):
        calculate_gear_ratio(0, 60)


def test_bridge():
    result = calculate("electrical power", {
        "voltage": 220,
        "current": 5
    })
    assert result["result"] == 1100
    assert result["unit"] == "W"


print("ARGON ENGINEER TEST MODULE READY")
