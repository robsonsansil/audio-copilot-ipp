from __future__ import annotations

import pytest

from src.live_audio_intelligence.api.exceptions import (
    APIUnavailableError,
    AnalysisError,
    AssistanceDisabledError,
    AssistanceNotFoundError,
    DetectionError,
    InvalidAssistanceModeError,
    InvalidConfidenceError,
    InvalidConfigurationError,
    InvalidContextError,
    InvalidIntentError,
    InvalidOperationError,
    LiveAudioIntelligenceError,
    PredictionError,
)


@pytest.mark.parametrize(
    "exception_class",
    [
        LiveAudioIntelligenceError,
        InvalidOperationError,
        AssistanceNotFoundError,
        AssistanceDisabledError,
        InvalidAssistanceModeError,
        InvalidContextError,
        InvalidIntentError,
        InvalidConfigurationError,
        InvalidConfidenceError,
        AnalysisError,
        PredictionError,
        DetectionError,
        APIUnavailableError,
    ],
)
def test_all_exceptions_are_exceptions(exception_class):
    exception = exception_class("error")

    assert isinstance(exception, Exception)


@pytest.mark.parametrize(
    "exception_class",
    [
        InvalidOperationError,
        AssistanceNotFoundError,
        AssistanceDisabledError,
        InvalidAssistanceModeError,
        InvalidContextError,
        InvalidIntentError,
        InvalidConfigurationError,
        InvalidConfidenceError,
        AnalysisError,
        PredictionError,
        DetectionError,
        APIUnavailableError,
    ],
)
def test_all_exceptions_inherit_from_base(exception_class):
    exception = exception_class("error")

    assert isinstance(exception, LiveAudioIntelligenceError)


@pytest.mark.parametrize(
    "exception_class",
    [
        LiveAudioIntelligenceError,
        InvalidOperationError,
        AssistanceNotFoundError,
        AssistanceDisabledError,
        InvalidAssistanceModeError,
        InvalidContextError,
        InvalidIntentError,
        InvalidConfigurationError,
        InvalidConfidenceError,
        AnalysisError,
        PredictionError,
        DetectionError,
        APIUnavailableError,
    ],
)
def test_exception_message_is_preserved(exception_class):
    message = "Test message"

    exception = exception_class(message)

    assert str(exception) == message


