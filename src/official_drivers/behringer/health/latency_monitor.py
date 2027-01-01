"""
Audio Copilot

Official Driver Plugin
Behringer

Latency monitor.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class BehringerLatencyMonitor:
    """
    Responsável por monitorar a latência da comunicação com
    uma console Behringer.

    Nesta implementação inicial as medições são mantidas
    apenas em memória para futura integração com o Console
    Driver Framework.
    """

    samples: list[float] = field(default_factory=list)

    def record(
        self,
        latency_ms: float,
    ) -> None:
        """
        Registra uma nova amostra de latência.
        """

        self.samples.append(float(latency_ms))

    def clear(self) -> None:
        """
        Remove todas as amostras registradas.
        """

        self.samples.clear()

    @property
    def count(self) -> int:
        """
        Quantidade de amostras registradas.
        """

        return len(self.samples)

    @property
    def minimum_latency(self) -> float:
        """
        Retorna a menor latência registrada.
        """

        if not self.samples:
            return 0.0

        return min(self.samples)

    @property
    def maximum_latency(self) -> float:
        """
        Retorna a maior latência registrada.
        """

        if not self.samples:
            return 0.0

        return max(self.samples)

    @property
    def average_latency(self) -> float:
        """
        Retorna a latência média registrada.
        """

        if not self.samples:
            return 0.0

        return sum(self.samples) / len(self.samples)
