"""
Audio Copilot

Categorias de
métricas
monitoradas pelo
Metrics Engine.
"""

from __future__ import annotations

from enum import Enum


class MetricCategory(
    str,
    Enum,
):
    """
    Categorias das
    métricas
    monitoradas pelo
    sistema.
    """

    AUDIO = (
        "audio"
    )

    SYSTEM = (
        "system"
    )

    PERFORMANCE = (
        "performance"
    )

    NETWORK = (
        "network"
    )

    DEVICE = (
        "device"
    )

    SYNCHRONIZATION = (
        "synchronization"
    )

    COMMUNICATION = (
        "communication"
    )

    STORAGE = (
        "storage"
    )

    CPU = (
        "cpu"
    )

    MEMORY = (
        "memory"
    )

    LATENCY = (
        "latency"
    )

    def is_audio(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        áudio.
        """

        return (
            self
            == MetricCategory.AUDIO
        )

    def is_system(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é do
        sistema.
        """

        return (
            self
            == MetricCategory.SYSTEM
        )

    def is_performance(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        desempenho.
        """

        return (
            self
            == MetricCategory.PERFORMANCE
        )

    def is_network(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        rede.
        """

        return (
            self
            == MetricCategory.NETWORK
        )

    def is_device(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        dispositivos.
        """

        return (
            self
            == MetricCategory.DEVICE
        )

    def is_synchronization(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        sincronização.
        """

        return (
            self
            == MetricCategory.SYNCHRONIZATION
        )

    def is_communication(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        comunicação.
        """

        return (
            self
            == MetricCategory.COMMUNICATION
        )

    def is_storage(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        armazenamento.
        """

        return (
            self
            == MetricCategory.STORAGE
        )

    def is_cpu(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        CPU.
        """

        return (
            self
            == MetricCategory.CPU
        )

    def is_memory(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        memória.
        """

        return (
            self
            == MetricCategory.MEMORY
        )

    def is_latency(
        self,
    ) -> bool:
        """
        Indica se a
        categoria é de
        latência.
        """

        return (
            self
            == MetricCategory.LATENCY
        )

