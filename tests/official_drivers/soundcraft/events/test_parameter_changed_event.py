"""
Tests for Parameter Changed Event.
"""

from datetime import datetime

from src.official_drivers.soundcraft.events.parameter_changed_event import (
    ParameterChangedEvent,
)


def test_should_create_parameter_changed_event() -> None:
    event = ParameterChangedEvent(
        parameter="gain",
        old_value=10.0,
        new_value=12.5,
    )

    assert event.parameter == "gain"
    assert event.old_value == 10.0
    assert event.new_value == 12.5
    assert isinstance(event.timestamp, datetime)


def test_changed_should_be_true_when_values_are_different() -> None:
    event = ParameterChangedEvent(
        parameter="mute",
        old_value=False,
        new_value=True,
    )

    assert event.changed is True


def test_changed_should_be_false_when_values_are_equal() -> None:
    event = ParameterChangedEvent(
        parameter="pan",
        old_value=0,
        new_value=0,
    )

    assert event.changed is False


def test_identifier_should_return_parameter_name() -> None:
    event = ParameterChangedEvent(
        parameter="eq.low.gain",
        old_value=-3.0,
        new_value=0.0,
    )

    assert event.identifier == "eq.low.gain"


def test_repr_should_contain_main_information() -> None:
    event = ParameterChangedEvent(
        parameter="aux1",
        old_value=0.25,
        new_value=0.75,
    )

    representation = repr(event)

    assert "ParameterChangedEvent" in representation
    assert "aux1" in representation
    assert "0.25" in representation
    assert "0.75" in representation
