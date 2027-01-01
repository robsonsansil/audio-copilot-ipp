from enum import Enum


class Severity(Enum):
    """
    Nível de severidade de um diagnóstico.
    """

    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    @property
    def label(self) -> str:
        labels = {
            Severity.INFO: "Informação",
            Severity.LOW: "Baixa",
            Severity.MEDIUM: "Média",
            Severity.HIGH: "Alta",
            Severity.CRITICAL: "Crítica",
        }
        return labels[self]


