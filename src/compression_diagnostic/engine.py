"""
Audio Copilot 

Motor de diagnóstico de compressão.
"""

from compression_diagnostic.analyzer import CompressionAnalyzer
from compression_diagnostic.result import CompressionResult


class CompressionEngine:
    """
    Executa a análise completa da compressão de um canal.
    """

    def __init__(self) -> None:
        self._analyzer = CompressionAnalyzer()

    def analyze(self, channel) -> CompressionResult:
        """
        Analisa a configuração de compressão do canal.

        Parameters
        ----------
        channel
            Canal a ser analisado.

        Returns
        -------
        CompressionResult
            Resultado da análise.
        """

        return self._analyzer.analyze(channel)

