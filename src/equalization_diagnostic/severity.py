"""
Audio Copilot 

Define os níveis de severidade
utilizados pelo diagnóstico
de equalização.
"""

from enum import IntEnum


class EqualizationSeverity(IntEnum):
    """
    Representa o nível de severidade
    de uma inconsistência encontrada
    durante a análise da equalização.
    """

    OK = 0

    INFO = 1

    WARNING = 2

    CRITICAL = 3

    def __str__(
        self,
    ) -> str:
        """
        Retorna uma representação
        amigável da severidade.
        """

        return self.name.title()

