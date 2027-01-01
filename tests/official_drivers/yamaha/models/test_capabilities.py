"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for capabilities model.
"""

from src.official_drivers.yamaha.models.capabilities import (
    Capabilities,
)


def test_default_values():
    capabilities = Capabilities()

    assert capabilities.supports_dante is False
    assert capabilities.supports_aes67 is False
    assert capabilities.supports_usb_recording is False
    assert capabilities.supports_scene_memory is False
    assert capabilities.supports_remote_control is False


def test_has_networking_false():
    capabilities = Capabilities()

    assert capabilities.has_networking is False


def test_has_networking_with_dante():
    capabilities = Capabilities(
        supports_dante=True,
    )

    assert capabilities.has_networking is True


def test_has_networking_with_aes67():
    capabilities = Capabilities(
        supports_aes67=True,
    )

    assert capabilities.has_networking is True


def test_has_networking_with_both():
    capabilities = Capabilities(
        supports_dante=True,
        supports_aes67=True,
    )

    assert capabilities.has_networking is True


def test_repr():
    capabilities = Capabilities(
        supports_dante=True,
        supports_aes67=False,
        supports_usb_recording=True,
    )

    expected = (
        "Capabilities("
        "dante=True, "
        "aes67=False, "
        "usb_recording=True)"
    )

    assert repr(capabilities) == expected


def test_dataclass_is_frozen():
    capabilities = Capabilities()

    try:
        capabilities.supports_dante = True
        assert False
    except AttributeError:
        assert True

