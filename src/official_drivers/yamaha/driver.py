"""
Audio Copilot

Official Driver Plugin
Yamaha

Driver base da Yamaha.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


@dataclass(slots=True)
class YamahaDriver:
    """
    Driver base do Official Driver Plugin da Yamaha.

    Responsável por representar o ponto de entrada para
    comunicação com consoles Yamaha.

    Nesta implementação inicial o driver apenas fornece
    informações institucionais do plugin.

    Futuramente será responsável por:

    - estabelecer comunicação com a console;
    - enviar comandos;
    - receber eventos;
    - sincronizar parâmetros;
    - gerenciar sessões;
    - integrar-se ao Console Driver Framework.
    """

    plugin: YamahaPlugin = field(default_factory=YamahaPlugin)

    def manufacturer(self) -> str:
        """
        Retorna o fabricante.
        """

        return MANUFACTURER

    def plugin_name(self) -> str:
        """
        Retorna o nome do plugin.
        """

        return self.plugin.plugin_name

    def version(self) -> str:
        """
        Retorna a versão do plugin.
        """

        return self.plugin.version

    def connect(self) -> bool:
        """
        Simula uma conexão.

        Nesta implementação inicial nenhuma conexão é
        estabelecida.
        """

        return False

    def disconnect(self) -> bool:
        """
        Simula o encerramento da conexão.
        """

        return True

    def is_connected(self) -> bool:
        """
        Indica se existe uma conexão ativa.

        Nesta implementação inicial sempre retorna False.
        """

        return False

    def __repr__(self) -> str:
        """
        Retorna a representação textual do driver.
        """

        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer()}', "
            f"plugin='{self.plugin_name()}', "
            f"version='{self.version()}')"
        )


