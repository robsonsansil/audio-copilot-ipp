"""
Tests for Device Filter.
"""

from src.official_drivers.soundcraft.discovery.device_filter import (
    DeviceFilter,
)


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante suportado.
    """
    device_filter = DeviceFilter()

    assert device_filter.manufacturer == "Soundcraft"


def test_supported_families() -> None:
    """
    Deve retornar as famílias suportadas.
    """
    device_filter = DeviceFilter()

    assert device_filter.supported_families == (
        "Ui",
        "Vi",
        "Si",
    )


def test_supported_models() -> None:
    """
    Deve conter todos os modelos previstos.
    """
    device_filter = DeviceFilter()

    assert "Ui24R" in device_filter.supported_models
    assert "Vi3000" in device_filter.supported_models
    assert "Si Performer" in device_filter.supported_models


def test_accept_valid_ui_device() -> None:
    """
    Deve aceitar um modelo Ui válido.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Soundcraft",
        "model": "Ui24R",
    }

    assert device_filter.accept(device) is True


def test_accept_valid_vi_device() -> None:
    """
    Deve aceitar um modelo Vi válido.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Soundcraft",
        "model": "Vi3000",
    }

    assert device_filter.accept(device) is True


def test_accept_valid_si_device() -> None:
    """
    Deve aceitar um modelo Si válido.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Soundcraft",
        "model": "Si Performer",
    }

    assert device_filter.accept(device) is True


def test_reject_invalid_manufacturer() -> None:
    """
    Deve rejeitar fabricante diferente.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Behringer",
        "model": "Ui24R",
    }

    assert device_filter.accept(device) is False


def test_accept_ignores_family() -> None:
    """
    A família não participa da validação.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Soundcraft",
        "family": "X32",
        "model": "Ui24R",
    }

    assert device_filter.accept(device) is True


def test_reject_invalid_model() -> None:
    """
    Deve rejeitar modelo desconhecido.
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Soundcraft",
        "model": "X32",
    }

    assert device_filter.accept(device) is False


def test_reject_method() -> None:
    """
    reject() deve ser o inverso de accept().
    """
    device_filter = DeviceFilter()

    device = {
        "manufacturer": "Behringer",
        "model": "X32",
    }

    assert device_filter.reject(device) is True


def test_filter_returns_only_supported_devices() -> None:
    """
    Deve filtrar apenas dispositivos suportados.
    """
    device_filter = DeviceFilter()

    devices = [
        {
            "manufacturer": "Soundcraft",
            "model": "Ui24R",
        },
        {
            "manufacturer": "Behringer",
            "model": "X32",
        },
        {
            "manufacturer": "Soundcraft",
            "model": "Vi3000",
        },
    ]

    filtered = device_filter.filter(devices)

    assert len(filtered) == 2
    assert filtered[0]["model"] == "Ui24R"
    assert filtered[1]["model"] == "Vi3000"


def test_filter_empty_list() -> None:
    """
    Deve aceitar lista vazia.
    """
    device_filter = DeviceFilter()

    assert device_filter.filter([]) == []


def test_repr() -> None:
    """
    __repr__ deve conter o fabricante.
    """
    device_filter = DeviceFilter()

    representation = repr(device_filter)

    assert "DeviceFilter" in representation
    assert "Soundcraft" in representation
