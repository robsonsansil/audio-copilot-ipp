from src.live_audio_intelligence.models.confidence_score import ConfidenceScore


def test_create_confidence_score():
    confidence = ConfidenceScore()

    assert confidence.score == 0.0
    assert confidence.evidences == {}
    assert confidence.metadata == {}


def test_create_confidence_score_with_all_fields():
    evidences = {
        "breathing": 22.0,
        "movement": 18.0,
        "rms": 16.0,
        "history": 24.0,
        "context": 20.0,
    }

    metadata = {
        "channel": 5,
        "intent": "speech",
    }

    confidence = ConfidenceScore(
        score=100.0,
        evidences=evidences,
        metadata=metadata,
    )

    assert confidence.score == 100.0
    assert confidence.evidences is evidences
    assert confidence.metadata is metadata


def test_evidences_are_independent_between_instances():
    confidence1 = ConfidenceScore()
    confidence2 = ConfidenceScore()

    confidence1.evidences["breathing"] = 22.0

    assert confidence1.evidences == {"breathing": 22.0}
    assert confidence2.evidences == {}


def test_metadata_is_independent_between_instances():
    confidence1 = ConfidenceScore()
    confidence2 = ConfidenceScore()

    confidence1.metadata["channel"] = 3

    assert confidence1.metadata == {"channel": 3}
    assert confidence2.metadata == {}


def test_score_can_be_zero():
    confidence = ConfidenceScore(score=0.0)

    assert confidence.score == 0.0


def test_score_can_be_hundred():
    confidence = ConfidenceScore(score=100.0)

    assert confidence.score == 100.0


def test_score_is_preserved():
    confidence = ConfidenceScore(score=87.35)

    assert confidence.score == 87.35


def test_preserve_evidences_reference():
    evidences = {
        "rms": 40.0,
    }

    confidence = ConfidenceScore(
        evidences=evidences,
    )

    assert confidence.evidences is evidences


def test_preserve_metadata_reference():
    metadata = {
        "source": "wireless_microphone",
    }

    confidence = ConfidenceScore(
        metadata=metadata,
    )

    assert confidence.metadata is metadata


def test_repr():
    confidence = ConfidenceScore(
        score=92.5,
        evidences={
            "breathing": 22.0,
            "rms": 18.0,
        },
    )

    representation = repr(confidence)

    assert "ConfidenceScore" in representation
    assert "92.50" in representation
    assert "2" in representation


