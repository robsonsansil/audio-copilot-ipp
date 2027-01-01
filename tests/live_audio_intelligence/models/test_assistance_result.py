from src.live_audio_intelligence.models.assistance_result import AssistanceResult


def test_create_assistance_result():
    result = AssistanceResult(success=True)

    assert result.success is True
    assert result.message == ""
    assert result.metadata == {}


def test_create_assistance_result_with_all_fields():
    metadata = {
        "channel": 7,
        "assistance": "Smart Unmute",
        "execution_time_ms": 18,
    }

    result = AssistanceResult(
        success=False,
        message="Channel is protected.",
        metadata=metadata,
    )

    assert result.success is False
    assert result.message == "Channel is protected."
    assert result.metadata is metadata


def test_metadata_is_independent_between_instances():
    result1 = AssistanceResult(success=True)
    result2 = AssistanceResult(success=True)

    result1.metadata["channel"] = 5

    assert result1.metadata == {"channel": 5}
    assert result2.metadata == {}


def test_success_can_be_true():
    result = AssistanceResult(success=True)

    assert result.success is True


def test_success_can_be_false():
    result = AssistanceResult(success=False)

    assert result.success is False


def test_message_is_preserved():
    message = "Smart Gate executed successfully."

    result = AssistanceResult(
        success=True,
        message=message,
    )

    assert result.message == message


def test_preserve_metadata_reference():
    metadata = {
        "operator": "Robson",
        "scene": "Sunday Morning",
    }

    result = AssistanceResult(
        success=True,
        metadata=metadata,
    )

    assert result.metadata is metadata


def test_repr_success():
    result = AssistanceResult(
        success=True,
        message="Executed.",
    )

    representation = repr(result)

    assert "AssistanceResult" in representation
    assert "success=True" in representation
    assert "Executed." in representation


def test_repr_failure():
    result = AssistanceResult(
        success=False,
        message="Execution failed.",
    )

    representation = repr(result)

    assert "AssistanceResult" in representation
    assert "success=False" in representation
    assert "Execution failed." in representation


