from src.live_audio_intelligence.models.context import Context


def test_create_context():
    context = Context(name="sermon")

    assert context.name == "sermon"
    assert context.metadata == {}


def test_create_context_with_metadata():
    metadata = {
        "scene": "Sunday Morning",
        "operator": "Robson",
        "snapshot": 5,
    }

    context = Context(
        name="worship",
        metadata=metadata,
    )

    assert context.name == "worship"
    assert context.metadata is metadata


def test_metadata_is_independent_between_instances():
    context1 = Context(name="sermon")
    context2 = Context(name="sermon")

    context1.metadata["key"] = "value"

    assert context1.metadata == {"key": "value"}
    assert context2.metadata == {}


def test_empty_name_is_preserved():
    context = Context(name="")

    assert context.name == ""


def test_metadata_preserves_values():
    metadata = {
        "service": "night",
        "speaker": "Pastor João",
        "duration": 45,
        "wireless": True,
    }

    context = Context(
        name="preaching",
        metadata=metadata,
    )

    assert context.metadata == metadata


def test_preserve_metadata_reference():
    metadata = {
        "snapshot": 10,
    }

    context = Context(
        name="announcement",
        metadata=metadata,
    )

    assert context.metadata is metadata


def test_repr():
    context = Context(name="holy_communion")

    representation = repr(context)

    assert "Context" in representation
    assert "holy_communion" in representation