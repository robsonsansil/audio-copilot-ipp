"""
Audio Copilot

I-110.1 — Framework

Testes unitários do núcleo do Console Driver Framework.

Nesta etapa (I-110.1), o Framework representa apenas a estrutura
central do Console Driver Framework, sem conhecer fabricantes,
modelos, protocolos ou consoles digitais.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.framework import Framework


class TestFramework:
    """
    Testes da classe Framework.
    """

    def test_creates_framework(self) -> None:
        """
        Deve criar corretamente uma instância de Framework.
        """
        framework = Framework(
            name="Console Driver Framework",
            version="1.0.0",
        )

        assert framework.name == "Console Driver Framework"
        assert framework.version == "1.0.0"
        assert isinstance(framework.id, str)
        assert len(framework.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Cada Framework deve possuir um identificador único.
        """
        framework1 = Framework(
            name="Framework",
            version="1.0.0",
        )

        framework2 = Framework(
            name="Framework",
            version="1.0.0",
        )

        assert framework1.id != framework2.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual esperada.
        """
        framework = Framework(
            name="Console Driver Framework",
            version="1.0.0",
        )

        representation = repr(framework)

        assert "Framework" in representation
        assert framework.id in representation
        assert "Console Driver Framework" in representation
        assert "1.0.0" in representation


