from datetime import UTC, datetime

from src.live_audio_intelligence.models.evidence import Evidence


def test_create_evidence():
    evidence = Evidence(
        evidence_type="breathing",
        channel=1,
    )

    assert evidence.evidence_type == "breathing"
    assert evidence.channel == 1
    assert evidence.value == 0.0
    assert evidence.confidence == 0.0
    assert isinstance(evidence.timestamp, datetime)
    assert evidence.timestamp.tzinfo is UTC
    assert evidence.metadata == {}


def test_create_evidence_with_all_fields():
    timestamp = datetime.now(UTC)

    metadata = {
        "operator": "Robson",
        "scene": "Sunday Morning",
    }

    evidence = Evidence(
        evidence_type="rms_growth",
        channel=7,
        value=0.82,
        confidence=0.96,
        timestamp=timestamp,
        metadata=metadata,
    )

    assert evidence.evidence_type == "rms_growth"
    assert evidence.channel == 7
    assert evidence.value == 0.82
    assert evidence.confidence == 0.96
    assert evidence.timestamp is timestamp
    assert evidence.metadata is metadata


def test_metadata_is_independent_between_instances():
    evidence1 = Evidence(
        evidence_type="breathing",
        channel=1,
    )

    evidence2 = Evidence(
        evidence_type="breathing",
        channel=2,
    )

    evidence1.metadata["test"] = True

    assert evidence1.metadata == {"test": True}
    assert evidence2.metadata == {}


def test_repr():
    evidence = Evidence(
        evidence_type="breathing",
        channel=5,
        value=0.75,
        confidence=0.91,
    )

    representation = repr(evidence)

    assert "Evidence" in representation
    assert "breathing" in representation
    assert "channel=5" in representation
    assert "value=0.75" in representation
    assert "confidence=0.91" in representation


def test_timestamp_is_generated_automatically():
    evidence = Evidence(
        evidence_type="transient",
        channel=3,
    )

    assert isinstance(evidence.timestamp, datetime)
    assert evidence.timestamp.tzinfo is UTC


def test_value_can_be_zero():
    evidence = Evidence(
        evidence_type="silence",
        channel=4,
        value=0.0,
    )

    assert evidence.value == 0.0


def test_confidence_can_be_one():
    evidence = Evidence(
        evidence_type="pick_attack",
        channel=8,
        confidence=1.0,
    )

    assert evidence.confidence == 1.0


def test_channel_number_is_preserved():
    evidence = Evidence(
        evidence_type="spectral_peak",
        channel=32,
    )

    assert evidence.channel == 32


