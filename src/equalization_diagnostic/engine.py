"""
Audio Copilot 

Engine responsável por executar o diagnóstico
de equalização.
"""

from equalization_diagnostic.analyzer import (
    EqualizationAnalyzer,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)


class EqualizationEngine:
    """
    Orquestra a execução do diagnóstico de
    equalização de um canal.
    """

    def __init__(self) -> None:
        """
        Inicializa o engine.
        """

        self._analyzer = EqualizationAnalyzer()

    @property
    def analyzer(self) -> EqualizationAnalyzer:
        """
        Retorna a instância do analisador.
        """

        return self._analyzer

    def analyze(
        self,
        channel,
    ) -> EqualizationResult:
        """
        Executa o diagnóstico de equalização
        para um canal.

        Parameters
        ----------
        channel
            Canal que será analisado.

        Returns
        -------
        EqualizationResult
            Resultado da análise.
        """

        return self._analyzer.analyze(channel)

