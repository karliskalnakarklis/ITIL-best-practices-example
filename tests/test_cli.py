"""Unit tests for the temperature conversion.

These run in CI on every push and pull request. A failing test blocks the
change, which is how the workflow protects service quality and stability.
"""

from versiondemo.cli import celsius_to_fahrenheit


def test_freezing_point():
    assert celsius_to_fahrenheit(0) == 32


def test_boiling_point():
    assert celsius_to_fahrenheit(100) == 212


def test_minus_forty_is_equal_on_both_scales():
    assert celsius_to_fahrenheit(-40) == -40
