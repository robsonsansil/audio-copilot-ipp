"""
Audio Copilot

Official Driver
Allen & Heath

Tests for Device Filter.
"""

from src.official_drivers.allen_heath.discovery.device_filter import (
    DeviceFilter,
)


def test_instance() -> None:
    """
    Deve instanciar o filtro.
    """

    device_filter = DeviceFilter()

    assert isinstance(
        device_filter,
        DeviceFilter,
    )


def test_filter_returns_list() -> None:
    """
    Deve retornar uma lista.
    """

    device_filter = DeviceFilter()

    devices = [
        object(),
        object(),
        object(),
    ]

    filtered = device_filter.filter(
        devices,
    )

    assert isinstance(
        filtered,
        list,
    )


def test_filter_returns_same_devices() -> None:
    """
    Deve retornar os dispositivos recebidos.
    """

    device_filter = DeviceFilter()

    devices = [
        object(),
        object(),
    ]

    filtered = device_filter.filter(
        devices,
    )

    assert filtered == devices


def test_filter_empty_collection() -> None:
    """
    Deve aceitar uma coleção vazia.
    """

    device_filter = DeviceFilter()

    filtered = device_filter.filter(
        [],
    )

    assert filtered == []


def test_call_uses_filter() -> None:
    """
    Deve permitir utilizar a instância como função.
    """

    device_filter = DeviceFilter()

    devices = [
        object(),
    ]

    assert (
        device_filter(
            devices,
        )
        == devices
    )


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    device_filter = DeviceFilter()

    representation = repr(
        device_filter,
    )

    assert "DeviceFilter" in representation
