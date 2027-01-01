from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from src.live_audio_intelligence.api.api_status import APIStatus


def test_default_status():
    status = APIStatus()

    assert status.available is True
    assert status.initialized is False
    assert status.monitoring is False
    assert status.analyzing is False
    assert status.assisting is False
    assert status.version == "1.0"


def test_custom_status():
    status = APIStatus(
        available=False,
        initialized=True,
        monitoring=True,
        analyzing=True,
        assisting=True,
        version="2.0",
    )

    assert status.available is False
    assert status.initialized is True
    assert status.monitoring is True
    assert status.analyzing is True
    assert status.assisting is True
    assert status.version == "2.0"


def test_is_available():
    status = APIStatus(available=False)

    assert status.is_available() is False


def test_is_initialized():
    status = APIStatus(initialized=True)

    assert status.is_initialized() is True


def test_is_monitoring():
    status = APIStatus(monitoring=True)

    assert status.is_monitoring() is True


def test_is_analyzing():
    status = APIStatus(analyzing=True)

    assert status.is_analyzing() is True


def test_is_assisting():
    status = APIStatus(assisting=True)

    assert status.is_assisting() is True


def test_api_status_is_immutable():
    status = APIStatus()

    with pytest.raises(FrozenInstanceError):
        status.available = False


