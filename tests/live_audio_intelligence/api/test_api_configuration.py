from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.live_audio_intelligence.api.api_configuration import APIConfiguration


def test_default_configuration():
    configuration = APIConfiguration()

    assert configuration.enabled is True
    assert configuration.history_enabled is True
    assert configuration.predictions_enabled is True
    assert configuration.analysis_enabled is True
    assert configuration.assistance_enabled is True


def test_custom_configuration():
    configuration = APIConfiguration(
        enabled=False,
        history_enabled=False,
        predictions_enabled=False,
        analysis_enabled=False,
        assistance_enabled=False,
    )

    assert configuration.enabled is False
    assert configuration.history_enabled is False
    assert configuration.predictions_enabled is False
    assert configuration.analysis_enabled is False
    assert configuration.assistance_enabled is False


def test_is_enabled():
    configuration = APIConfiguration(enabled=True)

    assert configuration.is_enabled() is True


def test_is_history_enabled():
    configuration = APIConfiguration(history_enabled=False)

    assert configuration.is_history_enabled() is False


def test_is_predictions_enabled():
    configuration = APIConfiguration(predictions_enabled=False)

    assert configuration.is_predictions_enabled() is False


def test_is_analysis_enabled():
    configuration = APIConfiguration(analysis_enabled=False)

    assert configuration.is_analysis_enabled() is False


def test_is_assistance_enabled():
    configuration = APIConfiguration(assistance_enabled=False)

    assert configuration.is_assistance_enabled() is False


def test_configuration_is_immutable():
    configuration = APIConfiguration()

    with pytest.raises(FrozenInstanceError):
        configuration.enabled = False


