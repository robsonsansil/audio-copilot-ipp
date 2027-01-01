"""
Testes unitários do módulo capability.py.

Audio Copilot

I-110.8 — Capability

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.capability import Capability


class TestCapability:
    """
    Testes da classe Capability.
    """

    def test_creates_capability(self) -> None:
        """
        Deve criar uma Capability corretamente.
        """
        capability = Capability(
            name="mute",
            description="Supports channel mute operation.",
        )

        assert capability.name == "mute"
        assert (
            capability.description
            == "Supports channel mute operation."
        )
        assert isinstance(capability.id, str)
        assert len(capability.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Cada Capability deve possuir um ID único.
        """
        capability1 = Capability(
            name="gain",
            description="Gain control.",
        )

        capability2 = Capability(
            name="eq",
            description="Equalizer control.",
        )

        assert capability1.id != capability2.id

    def test_repr(self) -> None:
        """
        Deve retornar uma representação textual válida.
        """
        capability = Capability(
            name="phantom_power",
            description="48V phantom power support.",
        )

        representation = repr(capability)

        assert "Capability" in representation
        assert capability.id in representation
        assert "phantom_power" in representation
        assert "48V phantom power support." in representation
