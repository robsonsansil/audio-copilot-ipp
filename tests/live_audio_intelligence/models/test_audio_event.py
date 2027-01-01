from datetime import UTC, datetime

from src.live_audio_intelligence.models.audio_event import AudioEvent


def test_create_audio_event():
    event = AudioEvent(
        event_type="speech_detected",
        channel=1,
    )

    assert event.event_type == "speech_detected"
    assert event.channel == 1
    assert event.intensity == 0.0
    assert isinstance(event.timestamp, datetime)
    assert event.timestamp.tzinfo is UTC
    assert event.metadata == {}


def test_create_audio_event_with_all_fields():
    timestamp = datetime.now(UTC)

    metadata = {
        "operator": "Robson",
        "scene": "Sunday Morning",
    }

    event = AudioEvent(
        event_type="rms_increase",
        channel=7,
        intensity=0.82,
        timestamp=timestamp,
        metadata=metadata,
    )

    assert event.event_type == "rms_increase"
    assert event.channel == 7
    assert event.intensity == 0.82
    assert event.timestamp is timestamp
    assert event.metadata is metadata


def test_metadata_is_independent_between_instances():
    event1 = AudioEvent(
        event_type="speech",
        channel=1,
    )

    event2 = AudioEvent(
        event_type="speech",
        channel=2,
    )

    event1.metadata["test"] = True

    assert event1.metadata == {"test": True}
    assert event2.metadata == {}


def test_repr():
    event = AudioEvent(
        event_type="speech",
        channel=5,
        intensity=0.75,
    )

    representation = repr(event)

    assert "AudioEvent" in representation
    assert "speech" in representation
    assert "channel=5" in representation
    assert "intensity=0.75" in representation


def test_timestamp_is_generated_automatically():
    event = AudioEvent(
        event_type="movement",
        channel=3,
    )

    assert isinstance(event.timestamp, datetime)
    assert event.timestamp.tzinfo is UTC


def test_intensity_can_be_zero():
    event = AudioEvent(
        event_type="noise",
        channel=4,
        intensity=0.0,
    )

    assert event.intensity == 0.0


def test_intensity_can_be_one():
    event = AudioEvent(
        event_type="peak",
        channel=8,
        intensity=1.0,
    )

    assert event.intensity == 1.0


def test_channel_number_is_preserved():
    event = AudioEvent(
        event_type="selection",
        channel=32,
    )

    assert event.channel == 32


