from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.live_audio_intelligence.api.api_capabilities import APICapabilities


def test_default_capabilities():
    capabilities = APICapabilities()

    assert capabilities.analyze is True
    assert capabilities.detect is True
    assert capabilities.predict is True
    assert capabilities.assist is True
    assert capabilities.enable is True
    assert capabilities.disable is True
    assert capabilities.status is True
    assert capabilities.history is True


def test_custom_capabilities():
    capabilities = APICapabilities(
        analyze=False,
        detect=False,
        predict=False,
        assist=False,
        enable=False,
        disable=False,
        status=False,
        history=False,
    )

    assert capabilities.analyze is False
    assert capabilities.detect is False
    assert capabilities.predict is False
    assert capabilities.assist is False
    assert capabilities.enable is False
    assert capabilities.disable is False
    assert capabilities.status is False
    assert capabilities.history is False


def test_can_analyze():
    capabilities = APICapabilities(analyze=False)

    assert capabilities.can_analyze() is False


def test_can_detect():
    capabilities = APICapabilities(detect=False)

    assert capabilities.can_detect() is False


def test_can_predict():
    capabilities = APICapabilities(predict=False)

    assert capabilities.can_predict() is False


def test_can_assist():
    capabilities = APICapabilities(assist=False)

    assert capabilities.can_assist() is False


def test_can_enable():
    capabilities = APICapabilities(enable=False)

    assert capabilities.can_enable() is False


def test_can_disable():
    capabilities = APICapabilities(disable=False)

    assert capabilities.can_disable() is False


def test_can_status():
    capabilities = APICapabilities(status=False)

    assert capabilities.can_status() is False


def test_can_history():
    capabilities = APICapabilities(history=False)

    assert capabilities.can_history() is False


def test_capabilities_are_immutable():
    capabilities = APICapabilities()

    with pytest.raises(FrozenInstanceError):
        capabilities.analyze = False


