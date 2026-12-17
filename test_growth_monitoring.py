import pytest
from growth_monitoring import calculate_bmi, classify_bmi, monitor_growth


def test_bmi_calculation():
    assert calculate_bmi(12, 1.0) == 12.0


def test_bmi_decimal():
    assert calculate_bmi(20, 2.0) == 5.0


def test_zero_weight():
    with pytest.raises(ValueError):
        calculate_bmi(0, 1.0)


def test_negative_weight():
    with pytest.raises(ValueError):
        calculate_bmi(-5, 1.0)


def test_zero_height():
    with pytest.raises(ValueError):
        calculate_bmi(10, 0)


def test_underweight():
    assert classify_bmi(17) == "Underweight"


def test_normal_weight():
    assert classify_bmi(22) == "Normal"


def test_overweight():
    assert classify_bmi(27) == "Overweight"


def test_obese():
    assert classify_bmi(32) == "Obese"


def test_child_name():
    result = monitor_growth("Child 1", 36, "Female", 12, 0.9)
    assert result["name"] == "Child 1"


def test_child_age():
    result = monitor_growth("Child 1", 36, "Female", 12, 0.9)
    assert result["age_months"] == 36


def test_child_gender():
    result = monitor_growth("Child 1", 36, "Female", 12, 0.9)
    assert result["gender"] == "Female"


def test_child_weight():
    result = monitor_growth("Child 1", 36, "Female", 12, 0.9)
    assert result["weight_kg"] == 12


def test_child_height():
    result = monitor_growth("Child 1", 36, "Female", 12, 0.9)
    assert result["height_m"] == 0.9


def test_empty_name():
    with pytest.raises(ValueError):
        monitor_growth("", 36, "Female", 12, 0.9)
