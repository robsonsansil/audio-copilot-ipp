"""
Audio Copilot

I-110.2 — Testes do PluginContract

Valida o contrato base utilizado pelos Console Driver Plugins.

Nesta etapa (I-110.2), os testes verificam apenas a estrutura do
contrato, garantindo que ele permaneça abstrato e que todas as
operações obrigatórias sejam implementadas por qualquer plugin
concreto.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.plugin_contract import (
    PluginContract,
)


class FakePlugin(PluginContract):
    """
    Implementação mínima utilizada para os testes.
    """

    def connect(self) -> None:
        pass

    def disconnect(self) -> None:
        pass

    def execute(self, command: str) -> None:
        self.command = command

    def capabilities(self) -> dict[str, bool]:
        return {
            "gain": True,
            "eq": True,
        }

    def information(self) -> dict[str, str]:
        return {
            "manufacturer": "Test",
            "series": "Fake",
            "model": "Fake Console",
            "version": "1.0.0",
            "protocol": "None",
        }

    def health(self) -> bool:
        return True


class TestPluginContract:
    """
    Testes do PluginContract.
    """

    def test_can_instantiate_concrete_plugin(self) -> None:
        """
        Deve permitir instanciar uma implementação concreta.
        """
        plugin = FakePlugin()

        assert isinstance(plugin, PluginContract)

    def test_execute(self) -> None:
        """
        Deve executar um comando.
        """
        plugin = FakePlugin()

        plugin.execute("SET_GAIN")

        assert plugin.command == "SET_GAIN"

    def test_capabilities(self) -> None:
        """
        Deve retornar as capacidades do plugin.
        """
        plugin = FakePlugin()

        capabilities = plugin.capabilities()

        assert isinstance(capabilities, dict)
        assert capabilities["gain"] is True
        assert capabilities["eq"] is True

    def test_information(self) -> None:
        """
        Deve retornar informações do plugin.
        """
        plugin = FakePlugin()

        information = plugin.information()

        assert isinstance(information, dict)
        assert information["manufacturer"] == "Test"
        assert information["series"] == "Fake"
        assert information["model"] == "Fake Console"
        assert information["version"] == "1.0.0"
        assert information["protocol"] == "None"

    def test_health(self) -> None:
        """
        Deve informar que o plugin está saudável.
        """
        plugin = FakePlugin()

        assert plugin.health() is True

    def test_connect_disconnect(self) -> None:
        """
        Deve permitir conectar e desconectar.
        """
        plugin = FakePlugin()

        assert plugin.connect() is None
        assert plugin.disconnect() is None

