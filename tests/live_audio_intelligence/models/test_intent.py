from src.live_audio_intelligence.models.intent import Intent


def test_create_intent():
    intent = Intent(name="speech")

    assert intent.name == "speech"
    assert intent.evidences == []
    assert intent.metadata == {}


def test_create_intent_with_all_fields():
    evidences = [
        "breathing",
        "rms_increase",
        "microphone_movement",
    ]

    metadata = {
        "channel": 1,
        "confidence": 0.92,
    }

    intent = Intent(
        name="speech",
        evidences=evidences,
        metadata=metadata,
    )

    assert intent.name == "speech"
    assert intent.evidences is evidences
    assert intent.metadata is metadata


def test_evidences_are_independent_between_instances():
    intent1 = Intent(name="speech")
    intent2 = Intent(name="speech")

    intent1.evidences.append("breathing")

    assert intent1.evidences == ["breathing"]
    assert intent2.evidences == []


def test_metadata_is_independent_between_instances():
    intent1 = Intent(name="speech")
    intent2 = Intent(name="speech")

    intent1.metadata["channel"] = 5

    assert intent1.metadata == {"channel": 5}
    assert intent2.metadata == {}


def test_empty_intent_name_is_preserved():
    intent = Intent(name="")

    assert intent.name == ""


def test_multiple_evidences_are_preserved():
    evidences = [
        "breathing",
        "rms_increase",
        "spectral_analysis",
        "history",
        "context",
    ]

    intent = Intent(
        name="speech",
        evidences=evidences,
    )

    assert len(intent.evidences) == 5
    assert intent.evidences == evidences


def test_repr():
    intent = Intent(
        name="instrument_play",
        evidences=[
            "transient",
            "pick_attack",
        ],
    )

    representation = repr(intent)

    assert "Intent" in representation
    assert "instrument_play" in representation
    assert "2" in representation


def test_preserve_reference():
    evidences = ["breathing"]

    intent = Intent(
        name="speech",
        evidences=evidences,
    )

    assert intent.evidences is evidences