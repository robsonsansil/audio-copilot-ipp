"""
Audio Copilot 

Níveis de severidade do diagnóstico de compressão.
"""

from enum import IntEnum


class CompressionSeverity(IntEnum):
    """
    Representa a severidade de uma inconsistência encontrada
    na configuração do compressor.
    """

    OK = 0
    INFO = 1
    WARNING = 2
    CRITICAL = 3

    def __str__(self) -> str:
        """
        Retorna a representação textual da severidade.
        """

        return self.name.title()

