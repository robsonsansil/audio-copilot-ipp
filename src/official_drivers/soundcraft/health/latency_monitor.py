"""
Audio Copilot

Official Driver Plugin
Soundcraft

Latency Monitor.
"""

from statistics import mean


class LatencyMonitor:
    """
    Responsável por monitorar a latência da
    comunicação com uma console Soundcraft.

    Nesta primeira implementação apenas os valores
    são armazenados em memória.
    """

    def __init__(self) -> None:
        self._samples: list[float] = []

    @property
    def samples(self) -> tuple[float, ...]:
        """
        Retorna todas as amostras registradas.
        """
        return tuple(self._samples)

    @property
    def average(self) -> float:
        """
        Retorna a latência média.
        """
        if not self._samples:
            return 0.0

        return mean(self._samples)

    @property
    def minimum(self) -> float:
        """
        Retorna a menor latência registrada.
        """
        if not self._samples:
            return 0.0

        return min(self._samples)

    @property
    def maximum(self) -> float:
        """
        Retorna a maior latência registrada.
        """
        if not self._samples:
            return 0.0

        return max(self._samples)

    def register(self, latency: float) -> None:
        """
        Registra uma nova amostra de latência.
        """
        self._samples.append(float(latency))

    def clear(self) -> None:
        """
        Remove todas as amostras registradas.
        """
        self._samples.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de amostras.
        """
        return len(self._samples)

    def reset(self) -> None:
        """
        Reinicia completamente o monitor.
        """
        self.clear()

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"samples={self.count()}, "
            f"average={self.average})"
        )
