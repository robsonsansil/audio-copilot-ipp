"""
Tests for Parameter Mapper.
"""

from src.official_drivers.soundcraft.converters.parameter_mapper import (
    ParameterMapper,
)


def test_create_parameter_mapper():
    mapper = ParameterMapper()

    assert mapper.count() == 0
    assert len(mapper) == 0
    assert mapper.parameters == {}
    assert mapper.all() == ()


def test_register_parameter():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")

    assert mapper.count() == 1
    assert mapper.exists("gain") is True
    assert mapper.get("gain") == "input.gain"


def test_register_replaces_existing_parameter():
    mapper = ParameterMapper()

    mapper.register("gain", "gain.old")
    mapper.register("gain", "gain.new")

    assert mapper.count() == 1
    assert mapper.get("gain") == "gain.new"


def test_unregister_parameter():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")
    mapper.unregister("gain")

    assert mapper.count() == 0
    assert mapper.get("gain") is None
    assert mapper.exists("gain") is False


def test_unregister_unknown_parameter():
    mapper = ParameterMapper()

    mapper.unregister("unknown")

    assert mapper.count() == 0


def test_get_returns_default():
    mapper = ParameterMapper()

    assert mapper.get("gain") is None
    assert mapper.get("gain", "default") == "default"


def test_exists():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")

    assert mapper.exists("gain") is True
    assert mapper.exists("mute") is False


def test_parameters_returns_copy():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")

    parameters = mapper.parameters
    parameters["mute"] = "channel.mute"

    assert mapper.count() == 1
    assert mapper.exists("mute") is False


def test_clear():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")
    mapper.register("mute", "channel.mute")

    mapper.clear()

    assert mapper.count() == 0
    assert mapper.parameters == {}
    assert mapper.all() == ()


def test_all():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")
    mapper.register("mute", "channel.mute")

    mappings = mapper.all()

    assert isinstance(mappings, tuple)
    assert mappings == (
        ("gain", "input.gain"),
        ("mute", "channel.mute"),
    )


def test_len():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")
    mapper.register("mute", "channel.mute")

    assert len(mapper) == 2


def test_contains():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")

    assert "gain" in mapper
    assert "mute" not in mapper


def test_repr():
    mapper = ParameterMapper()

    mapper.register("gain", "input.gain")

    representation = repr(mapper)

    assert "ParameterMapper" in representation
    assert "parameters=1" in representation
