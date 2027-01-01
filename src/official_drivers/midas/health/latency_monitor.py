"""
Audio Copilot

Official Driver Plugin
Midas

Latency monitor.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MidasLatencyMonitor:
    """
    Responsável pelo monitoramento da latência de comunicação
    com consoles Midas.

    Nesta implementação inicial o monitor mantém apenas o
    último valor de latência medido e estatísticas simples.
    Futuramente será integrado ao Console Driver Framework
    para monitoramento contínuo da rede, geração de eventos,
    análise de desempenho e detecção automática de degradação
    da comunicação.
    """

    latency_ms: float = 0.0

    minimum_latency: float = 0.0

    maximum_latency: float = 0.0

    sample_count: int = 0

    def update(
        self,
        latency_ms: float,
    ) -> None:
        """
        Atualiza a latência monitorada.
        """

        self.latency_ms = latency_ms

        if self.sample_count == 0:
            self.minimum_latency = latency_ms
            self.maximum_latency = latency_ms
        else:
            self.minimum_latency = min(
                self.minimum_latency,
                latency_ms,
            )
            self.maximum_latency = max(
                self.maximum_latency,
                latency_ms,
            )

        self.sample_count += 1

    def reset(self) -> None:
        """
        Reinicia as estatísticas do monitor.
        """

        self.latency_ms = 0.0
        self.minimum_latency = 0.0
        self.maximum_latency = 0.0
        self.sample_count = 0

    def has_samples(self) -> bool:
        """
        Indica se existem amostras registradas.
        """

        return self.sample_count > 0

    def average_latency(self) -> float:
        """
        Retorna a latência média.

        Nesta implementação inicial, retorna a última
        latência registrada.
        """

        return self.latency_ms

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"latency_ms={self.latency_ms}, "
            f"samples={self.sample_count})"
        )
