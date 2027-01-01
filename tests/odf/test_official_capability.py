"""
Testes unitários para official_driver_framework.official_capability.
"""

from official_driver_framework.official_capability import OfficialCapability


def test_create_capability():
    capability = OfficialCapability(_name="snapshots")

    assert capability.name == "snapshots"
    assert capability.supported is False
    assert capability.aliases == ()


def test_supported_capability():
    capability = OfficialCapability(
        _name="snapshots",
        _supported=True,
    )

    assert capability.supported is True
    assert bool(capability) is True


def test_unsupported_capability():
    capability = OfficialCapability(
        _name="snapshots",
        _supported=False,
    )

    assert capability.supported is False
    assert bool(capability) is False


def test_matches_canonical_name():
    capability = OfficialCapability(
        _name="snapshots",
        _supported=True,
    )

    assert capability.matches("snapshots")
    assert capability.matches("SNAPSHOTS")
    assert capability.matches("Snapshots")


def test_matches_alias():
    capability = OfficialCapability(
        _name="snapshots",
        aliases=("scenes", "snapshot"),
    )

    assert capability.matches("scenes")
    assert capability.matches("SCENES")
    assert capability.matches("snapshot")


def test_matches_ignores_spaces():
    capability = OfficialCapability(
        _name="snapshots",
        aliases=("scenes",),
    )

    assert capability.matches("  snapshots  ")
    assert capability.matches("  scenes  ")


def test_matches_invalid_name():
    capability = OfficialCapability(
        _name="snapshots",
        aliases=("scenes",),
    )

    assert capability.matches("groups") is False
    assert capability.matches("recording") is False


def test_as_dict():
    capability = OfficialCapability(
        _name="recording",
        _supported=True,
        aliases=("rec",),
    )

    expected = {
        "name": "recording",
        "supported": True,
        "aliases": ("rec",),
    }

    assert capability.as_dict() == expected


def test_repr_contains_information():
    capability = OfficialCapability(
        _name="groups",
        _supported=True,
    )

    representation = repr(capability)

    assert "OfficialCapability" in representation
    assert "groups" in representation
    assert "True" in representation


def test_name_property():
    capability = OfficialCapability(_name="dca")

    assert capability.name == "dca"


def test_supported_property():
    capability = OfficialCapability(
        _name="remote_control",
        _supported=True,
    )

    assert capability.supported is True


def test_aliases_are_preserved():
    aliases = ("scene", "snapshot")

    capability = OfficialCapability(
        _name="snapshots",
        aliases=aliases,
    )

    assert capability.aliases == aliases


def test_empty_aliases_do_not_match_unknown_name():
    capability = OfficialCapability(_name="groups")

    assert capability.matches("scene") is False


def test_bool_false_when_not_supported():
    capability = OfficialCapability(
        _name="recording",
        _supported=False,
    )

    assert not capability


def test_bool_true_when_supported():
    capability = OfficialCapability(
        _name="recording",
        _supported=True,
    )

    assert capability

