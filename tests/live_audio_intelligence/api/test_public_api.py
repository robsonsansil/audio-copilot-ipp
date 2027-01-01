"""
test_public_api.py

Testes unitários do módulo PublicAPI.

Fase:
    I-105.6 - Public API
"""

import pytest

from src.live_audio_intelligence.api.api_capabilities import APICapabilities
from src.live_audio_intelligence.api.api_configuration import APIConfiguration
from src.live_audio_intelligence.api.api_history import APIHistory
from src.live_audio_intelligence.api.api_status import APIStatus
from src.live_audio_intelligence.api.public_api import PublicAPI


# ----------------------------------------------------------------------
# Construção
# ----------------------------------------------------------------------


def test_public_api_can_be_instantiated():
    api = PublicAPI()

    assert api is not None


# ----------------------------------------------------------------------
# Objetos internos
# ----------------------------------------------------------------------


def test_configuration_object_exists():
    api = PublicAPI()

    assert isinstance(api.configuration, APIConfiguration)


def test_status_object_exists():
    api = PublicAPI()

    assert isinstance(api.status, APIStatus)


def test_history_object_exists():
    api = PublicAPI()

    assert isinstance(api.history, APIHistory)


def test_capabilities_object_exists():
    api = PublicAPI()

    assert isinstance(api.capabilities, APICapabilities)


# ----------------------------------------------------------------------
# Métodos oficiais
# ----------------------------------------------------------------------


def test_analyze_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.analyze()


def test_detect_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.detect()


def test_predict_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.predict()


def test_assist_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.assist()


def test_enable_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.enable()


def test_disable_not_implemented():
    api = PublicAPI()

    with pytest.raises(NotImplementedError):
        api.disable()


# ----------------------------------------------------------------------
# Interface pública
# ----------------------------------------------------------------------


def test_public_api_exposes_expected_attributes():
    api = PublicAPI()

    assert hasattr(api, "configuration")
    assert hasattr(api, "status")
    assert hasattr(api, "history")
    assert hasattr(api, "capabilities")


def test_public_api_exposes_expected_methods():
    api = PublicAPI()

    assert callable(api.analyze)
    assert callable(api.detect)
    assert callable(api.predict)
    assert callable(api.assist)
    assert callable(api.enable)
    assert callable(api.disable)


