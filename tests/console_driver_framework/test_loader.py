"""
Audio Copilot

I-110.4 — Loader

Testes unitários da classe Loader.

Nesta etapa (I-110.4), o Loader é responsável apenas por representar
uma operação de carregamento de Plugin em memória.

Nenhum carregamento dinâmico, descoberta de consoles,
abertura de conexões ou comunicação com equipamentos externos é
realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.loader import Loader


class TestLoader:
    """
    Testes da classe Loader.
    """

    def test_creates_loader(self) -> None:
        """
        Deve criar um Loader corretamente.
        """
        loader = Loader(
            plugin_name="Ui24R Plugin",
            plugin_version="1.0.0",
        )

        assert loader.plugin_name == "Ui24R Plugin"
        assert loader.plugin_version == "1.0.0"
        assert isinstance(loader.id, str)
        assert len(loader.id) > 0

    def test_generates_unique_ids(self) -> None:
        """
        Deve gerar identificadores únicos.
        """
        loader1 = Loader(
            plugin_name="Plugin A",
            plugin_version="1.0.0",
        )

        loader2 = Loader(
            plugin_name="Plugin B",
            plugin_version="1.0.0",
        )

        assert loader1.id != loader2.id

    def test_repr(self) -> None:
        """
        Deve retornar a representação textual correta.
        """
        loader = Loader(
            plugin_name="Ui24R Plugin",
            plugin_version="1.0.0",
        )

        expected = (
            f"Loader("
            f"id='{loader.id}', "
            f"plugin_name='Ui24R Plugin', "
            f"plugin_version='1.0.0')"
        )

        assert repr(loader) == expected

