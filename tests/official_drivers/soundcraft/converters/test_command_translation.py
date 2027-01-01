"""
Tests for Command Translation.
"""

from src.official_drivers.soundcraft.converters.command_translation import (
    CommandTranslation,
)


def test_create_command_translation():
    translation = CommandTranslation()

    assert translation.count() == 0
    assert len(translation) == 0
    assert translation.commands == {}


def test_register_command():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")

    assert translation.count() == 1
    assert translation.exists("mute")
    assert translation.get("mute") == "SET_MUTE"


def test_register_overwrites_existing_command():
    translation = CommandTranslation()

    translation.register("mute", "CMD1")
    translation.register("mute", "CMD2")

    assert translation.count() == 1
    assert translation.get("mute") == "CMD2"


def test_unregister_command():
    translation = CommandTranslation()

    translation.register("gain", "SET_GAIN")
    translation.unregister("gain")

    assert translation.count() == 0
    assert translation.exists("gain") is False
    assert translation.get("gain") is None


def test_unregister_unknown_command():
    translation = CommandTranslation()

    translation.unregister("unknown")

    assert translation.count() == 0


def test_get_default_value():
    translation = CommandTranslation()

    assert translation.get("mute", "DEFAULT") == "DEFAULT"


def test_exists():
    translation = CommandTranslation()

    translation.register("pan", "SET_PAN")

    assert translation.exists("pan") is True
    assert translation.exists("gain") is False


def test_clear():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")
    translation.register("gain", "SET_GAIN")

    translation.clear()

    assert translation.count() == 0
    assert translation.commands == {}


def test_all():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")
    translation.register("gain", "SET_GAIN")

    items = translation.all()

    assert len(items) == 2
    assert ("mute", "SET_MUTE") in items
    assert ("gain", "SET_GAIN") in items


def test_commands_returns_copy():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")

    commands = translation.commands
    commands["gain"] = "SET_GAIN"

    assert translation.count() == 1
    assert translation.exists("gain") is False


def test_len():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")
    translation.register("gain", "SET_GAIN")

    assert len(translation) == 2


def test_contains():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")

    assert "mute" in translation
    assert "gain" not in translation


def test_repr():
    translation = CommandTranslation()

    translation.register("mute", "SET_MUTE")

    assert (
        repr(translation)
        == "CommandTranslation(commands=1)"
    )
