"""
Audio Copilot

Official Driver Plugin
Yamaha

Heartbeat manager.
"""

from dataclasses import dataclass, field

from src.official_drivers.yamaha.session import (
    YamahaSession,
)


@dataclass(slots=True)
class YamahaHeartbeat:
    """
    Gerencia o heartbeat entre a aplicação e uma console Yamaha.

    Nesta implementação inicial o heartbeat apenas mantém
    seu estado de execução.

    Futuramente este componente será responsável por:

    - envio periódico de heartbeat;
    - monitoramento da conexão;
    - detecção de timeout;
    - reconexão automática;
    - estatísticas de latência;
    - integração com Session Manager.
    """

    session: YamahaSession = field(
        default_factory=YamahaSession
    )

    _running: bool = False

    def start(self) -> None:
        """
        Inicia o heartbeat.
        """

        if not self.session.is_active():
            self.session.open()

        self._running = True

    def stop(self) -> None:
        """
        Interrompe o heartbeat.
        """

        self._running = False

    def is_running(self) -> bool:
        """
        Indica se o heartbeat está em execução.
        """

        return self._running

    def manufacturer(self) -> str:
        """
        Retorna o fabricante.
        """

        return self.session.manufacturer()

    def plugin_name(self) -> str:
        """
        Retorna o nome do plugin.
        """

        return self.session.plugin_name()

    def version(self) -> str:
        """
        Retorna a versão do plugin.
        """

        return self.session.version()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"running={self._running}, "
            f"manufacturer='{self.manufacturer()}')"
        )



