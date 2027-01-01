"""
Testes unitários para official_driver_framework.official_capabilities.
"""

from official_driver_framework.official_capabilities import OfficialCapabilities
from official_driver_framework.official_capability import OfficialCapability


def create_capabilities() -> OfficialCapabilities:
    """Cria um conjunto de capabilities para os testes."""
    return OfficialCapabilities(
        items=(
            OfficialCapability(
                _name="snapshots",
                _supported=True,
                aliases=("scenes",),
            ),
            OfficialCapability(
                _name="dca",
                _supported=True,
            ),
            OfficialCapability(
                _name="groups",
                _supported=False,
            ),
            OfficialCapability(
                _name="recording",
                _supported=False,
            ),
        )
    )


def test_create_empty_collection():
    capabilities = OfficialCapabilities()

    assert len(capabilities) == 0
    assert tuple(capabilities) == ()
    assert bool(capabilities) is False


def test_len():
    capabilities = create_capabilities()

    assert len(capabilities) == 4


def test_iter():
    capabilities = create_capabilities()

    names = [capability.name for capability in capabilities]

    assert names == [
        "snapshots",
        "dca",
        "groups",
        "recording",
    ]


def test_bool_true_when_any_capability_supported():
    capabilities = create_capabilities()

    assert bool(capabilities) is True


def test_bool_false_when_no_supported_capabilities():
    capabilities = OfficialCapabilities(
        items=(
            OfficialCapability(_name="groups"),
            OfficialCapability(_name="recording"),
        )
    )

    assert bool(capabilities) is False


def test_has_existing_capability():
    capabilities = create_capabilities()

    assert capabilities.has("snapshots") is True
    assert capabilities.has("dca") is True
    assert capabilities.has("groups") is False


def test_has_alias():
    capabilities = create_capabilities()

    assert capabilities.has("scenes") is True


def test_has_unknown_capability():
    capabilities = create_capabilities()

    assert capabilities.has("phantom") is False


def test_get_existing_capability():
    capabilities = create_capabilities()

    capability = capabilities.get("dca")

    assert capability is not None
    assert capability.name == "dca"
    assert capability.supported is True


def test_get_alias():
    capabilities = create_capabilities()

    capability = capabilities.get("scenes")

    assert capability is not None
    assert capability.name == "snapshots"


def test_get_unknown_returns_none():
    capabilities = create_capabilities()

    assert capabilities.get("usb") is None


def test_names():
    capabilities = create_capabilities()

    assert capabilities.names() == (
        "snapshots",
        "dca",
        "groups",
        "recording",
    )


def test_supported():
    capabilities = create_capabilities()

    supported = capabilities.supported()

    assert len(supported) == 2
    assert supported[0].name == "snapshots"
    assert supported[1].name == "dca"


def test_unsupported():
    capabilities = create_capabilities()

    unsupported = capabilities.unsupported()

    assert len(unsupported) == 2
    assert unsupported[0].name == "groups"
    assert unsupported[1].name == "recording"


def test_as_dict():
    capabilities = create_capabilities()

    assert capabilities.as_dict() == {
        "snapshots": True,
        "dca": True,
        "groups": False,
        "recording": False,
    }


def test_contains_operator():
    capabilities = create_capabilities()

    assert "snapshots" in capabilities
    assert "scenes" in capabilities
    assert "groups" in capabilities
    assert "phantom" not in capabilities


def test_contains_non_string():
    capabilities = create_capabilities()

    assert 123 not in capabilities
    assert None not in capabilities
    assert object() not in capabilities


def test_repr():
    capabilities = create_capabilities()

    representation = repr(capabilities)

    assert "OfficialCapabilities" in representation
    assert "snapshots" in representation
    assert "dca" in representation
    assert "groups" in representation
    assert "recording" in representation

