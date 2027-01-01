"""
Testes do
MetricCategory.
"""

from __future__ import annotations

from metrics_engine.metric_category import (
    MetricCategory,
)


def test_enum_values() -> None:
    """
    Deve possuir
    todos os valores
    esperados.
    """

    assert (
        MetricCategory.AUDIO.value
        == "audio"
    )

    assert (
        MetricCategory.SYSTEM.value
        == "system"
    )

    assert (
        MetricCategory.PERFORMANCE.value
        == "performance"
    )

    assert (
        MetricCategory.NETWORK.value
        == "network"
    )

    assert (
        MetricCategory.DEVICE.value
        == "device"
    )

    assert (
        MetricCategory.SYNCHRONIZATION.value
        == "synchronization"
    )

    assert (
        MetricCategory.COMMUNICATION.value
        == "communication"
    )

    assert (
        MetricCategory.STORAGE.value
        == "storage"
    )

    assert (
        MetricCategory.CPU.value
        == "cpu"
    )

    assert (
        MetricCategory.MEMORY.value
        == "memory"
    )

    assert (
        MetricCategory.LATENCY.value
        == "latency"
    )


def test_is_audio() -> None:
    """
    Deve identificar
    categoria de
    áudio.
    """

    assert (
        MetricCategory.AUDIO.is_audio()
        is True
    )

    assert (
        MetricCategory.SYSTEM.is_audio()
        is False
    )


def test_is_system() -> None:
    """
    Deve identificar
    categoria de
    sistema.
    """

    assert (
        MetricCategory.SYSTEM.is_system()
        is True
    )

    assert (
        MetricCategory.AUDIO.is_system()
        is False
    )


def test_is_performance() -> None:
    """
    Deve identificar
    categoria de
    desempenho.
    """

    assert (
        MetricCategory.PERFORMANCE.is_performance()
        is True
    )

    assert (
        MetricCategory.AUDIO.is_performance()
        is False
    )


def test_is_network() -> None:
    """
    Deve identificar
    categoria de
    rede.
    """

    assert (
        MetricCategory.NETWORK.is_network()
        is True
    )

    assert (
        MetricCategory.SYSTEM.is_network()
        is False
    )


def test_is_device() -> None:
    """
    Deve identificar
    categoria de
    dispositivo.
    """

    assert (
        MetricCategory.DEVICE.is_device()
        is True
    )

    assert (
        MetricCategory.AUDIO.is_device()
        is False
    )


def test_is_synchronization() -> None:
    """
    Deve identificar
    categoria de
    sincronização.
    """

    assert (
        MetricCategory.SYNCHRONIZATION.is_synchronization()
        is True
    )

    assert (
        MetricCategory.NETWORK.is_synchronization()
        is False
    )


def test_is_communication() -> None:
    """
    Deve identificar
    categoria de
    comunicação.
    """

    assert (
        MetricCategory.COMMUNICATION.is_communication()
        is True
    )

    assert (
        MetricCategory.SYSTEM.is_communication()
        is False
    )


def test_is_storage() -> None:
    """
    Deve identificar
    categoria de
    armazenamento.
    """

    assert (
        MetricCategory.STORAGE.is_storage()
        is True
    )

    assert (
        MetricCategory.AUDIO.is_storage()
        is False
    )


def test_is_cpu() -> None:
    """
    Deve identificar
    categoria de
    CPU.
    """

    assert (
        MetricCategory.CPU.is_cpu()
        is True
    )

    assert (
        MetricCategory.MEMORY.is_cpu()
        is False
    )


def test_is_memory() -> None:
    """
    Deve identificar
    categoria de
    memória.
    """

    assert (
        MetricCategory.MEMORY.is_memory()
        is True
    )

    assert (
        MetricCategory.CPU.is_memory()
        is False
    )


def test_is_latency() -> None:
    """
    Deve identificar
    categoria de
    latência.
    """

    assert (
        MetricCategory.LATENCY.is_latency()
        is True
    )

    assert (
        MetricCategory.SYSTEM.is_latency()
        is False
    )


def test_total_categories() -> None:
    """
    Deve possuir
    onze categorias.
    """

    assert (
        len(
            MetricCategory,
        )
        == 11
    )


