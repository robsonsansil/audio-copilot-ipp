"""
Audio Copilot

Official Driver Plugin
Soundcraft

Heartbeat Monitor.
"""

from datetime import datetime


class HeartbeatMonitor:
    """
    Responsável por monitorar o heartbeat da
    comunicação com uma console Soundcraft.

    Nesta primeira implementação nenhum heartbeat
    real é transmitido. Apenas o estado lógico do
    monitor é controlado.
    """

    DEFAULT_TIMEOUT = 5.0

    def __init__(
        self,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self._timeout = timeout
        self._running = False
        self._last_heartbeat: datetime | None = None

    @property
    def timeout(self) -> float:
        """
        Retorna o tempo máximo permitido entre
        heartbeats.
        """
        return self._timeout

    @property
    def running(self) -> bool:
        """
        Indica se o monitor está em execução.
        """
        return self._running

    @property
    def last_heartbeat(self) -> datetime | None:
        """
        Retorna o instante do último heartbeat.
        """
        return self._last_heartbeat

    def start(self) -> None:
        """
        Inicia o monitor.
        """
        self._running = True
        self._last_heartbeat = datetime.now()

    def stop(self) -> None:
        """
        Encerra o monitor.
        """
        self._running = False

    def heartbeat(self) -> None:
        """
        Registra um novo heartbeat.
        """
        self._last_heartbeat = datetime.now()

    def timeout_expired(self) -> bool:
        """
        Verifica se ocorreu timeout.

        Nesta implementação apenas verifica se o
        monitor está ativo e existe um heartbeat
        registrado.
        """
        return (
            self.running
            and self._last_heartbeat is not None
        )

    def reset(self) -> None:
        """
        Reinicia completamente o monitor.
        """
        self._running = False
        self._last_heartbeat = None

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"running={self.running}, "
            f"timeout={self.timeout})"
        )
