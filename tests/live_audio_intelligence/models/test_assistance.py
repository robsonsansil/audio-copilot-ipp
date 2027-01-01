from src.live_audio_intelligence.models.assistance import Assistance


def test_create_assistance():
    assistance = Assistance(name="Smart Unmute")

    assert assistance.name == "Smart Unmute"
    assert assistance.enabled is True
    assert assistance.parameters == {}
    assert assistance.metadata == {}


def test_create_assistance_with_all_fields():
    parameters = {
        "timeout": 2.5,
        "threshold": -42.0,
        "pre_open": True,
    }

    metadata = {
        "channel": 5,
        "operator": "Robson",
    }

    assistance = Assistance(
        name="Smart Gate",
        enabled=False,
        parameters=parameters,
        metadata=metadata,
    )

    assert assistance.name == "Smart Gate"
    assert assistance.enabled is False
    assert assistance.parameters is parameters
    assert assistance.metadata is metadata


def test_parameters_are_independent_between_instances():
    assistance1 = Assistance(name="Smart EQ")
    assistance2 = Assistance(name="Smart EQ")

    assistance1.parameters["gain"] = 3.0

    assert assistance1.parameters == {"gain": 3.0}
    assert assistance2.parameters == {}


def test_metadata_is_independent_between_instances():
    assistance1 = Assistance(name="Smart AUX")
    assistance2 = Assistance(name="Smart AUX")

    assistance1.metadata["aux"] = 1

    assert assistance1.metadata == {"aux": 1}
    assert assistance2.metadata == {}


def test_enabled_can_be_true():
    assistance = Assistance(
        name="Smart Compressor",
        enabled=True,
    )

    assert assistance.enabled is True


def test_enabled_can_be_false():
    assistance = Assistance(
        name="Smart Compressor",
        enabled=False,
    )

    assert assistance.enabled is False


def test_preserve_parameters_reference():
    parameters = {
        "attack": 15,
        "release": 100,
    }

    assistance = Assistance(
        name="Smart Compressor",
        parameters=parameters,
    )

    assert assistance.parameters is parameters


def test_preserve_metadata_reference():
    metadata = {
        "scene": "Sunday Morning",
    }

    assistance = Assistance(
        name="Smart Routing",
        metadata=metadata,
    )

    assert assistance.metadata is metadata


def test_repr():
    assistance = Assistance(
        name="Smart Unmute",
        enabled=True,
    )

    representation = repr(assistance)

    assert "Assistance" in representation
    assert "Smart Unmute" in representation
    assert "True" in representation


