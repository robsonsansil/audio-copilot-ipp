"""
Audio Copilot

Official Driver Plugin
Soundcraft

Broadcast Discovery.
"""

from typing import Any


class Broadcast:
    """
    Responsável por enviar mensagens de descoberta
    para localizar consoles Soundcraft na rede.

    Nesta primeira implementação nenhuma comunicação
    de rede é realizada. O Broadcast apenas simula
    o envio das mensagens de descoberta.
    """

    DEFAULT_PORT = 0

    DEFAULT_TIMEOUT = 3.0

    def __init__(
        self,
        port: int = DEFAULT_PORT,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self._port = port
        self._timeout = timeout
        self._running = False

    @property
    def port(self) -> int:
        """
        Porta utilizada para o broadcast.
        """
        return self._port

    @property
    def timeout(self) -> float:
        """
        Tempo máximo de espera pela resposta.
        """
        return self._timeout

    @property
    def running(self) -> bool:
        """
        Indica se existe um broadcast em execução.
        """
        return self._running

    def start(self) -> None:
        """
        Inicia o processo de broadcast.
        """
        self._running = True

    def stop(self) -> None:
        """
        Finaliza o processo de broadcast.
        """
        self._running = False

    def discover(self) -> list[dict[str, Any]]:
        """
        Executa uma descoberta de dispositivos.

        Nesta primeira implementação nenhuma
        comunicação é realizada.

        Returns
        -------
        list[dict]
            Lista vazia.
        """
        return []

    def reset(self) -> None:
        """
        Reinicia o estado interno.
        """
        self.stop()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"port={self.port}, "
            f"timeout={self.timeout}, "
            f"running={self.running})"
        )
