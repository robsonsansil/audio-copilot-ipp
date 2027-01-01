"""
Public exceptions for the Live Audio Intelligence API.
"""

from __future__ import annotations


class LiveAudioIntelligenceError(Exception):
    """Base exception for the Live Audio Intelligence API."""


class InvalidOperationError(LiveAudioIntelligenceError):
    """Raised when an operation is not allowed."""


class AssistanceNotFoundError(LiveAudioIntelligenceError):
    """Raised when an assistance cannot be found."""


class AssistanceDisabledError(LiveAudioIntelligenceError):
    """Raised when an assistance is disabled."""


class InvalidAssistanceModeError(LiveAudioIntelligenceError):
    """Raised when an invalid assistance mode is provided."""


class InvalidContextError(LiveAudioIntelligenceError):
    """Raised when an invalid operational context is provided."""


class InvalidIntentError(LiveAudioIntelligenceError):
    """Raised when an invalid intent is provided."""


class InvalidConfigurationError(LiveAudioIntelligenceError):
    """Raised when the API configuration is invalid."""


class InvalidConfidenceError(LiveAudioIntelligenceError):
    """Raised when an invalid confidence score is provided."""


class AnalysisError(LiveAudioIntelligenceError):
    """Raised when an analysis operation fails."""


class PredictionError(LiveAudioIntelligenceError):
    """Raised when a prediction operation fails."""


class DetectionError(LiveAudioIntelligenceError):
    """Raised when a detection operation fails."""


class APIUnavailableError(LiveAudioIntelligenceError):
    """Raised when the API is unavailable."""

