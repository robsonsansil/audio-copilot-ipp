"""
Audio Copilot 
Feedback Engine

Executa o diagnóstico de risco de microfonia.
"""

from __future__ import annotations

from audio.mixer import Mixer

from feedback.analyzer import FeedbackAnalyzer
from feedback.result import FeedbackResult


class FeedbackEngine:
    """
    Motor responsável por executar o diagnóstico
    de microfonia.
    """

    def __init__(self) -> None:
        """
        Inicializa o motor.
        """

        self._analyzer = FeedbackAnalyzer()

    @property
    def analyzer(self) -> FeedbackAnalyzer:
        """
        Retorna o analisador utilizado pelo motor.
        """

        return self._analyzer

    def execute(
        self,
        mixer: Mixer,
    ) -> FeedbackResult:
        """
        Executa o diagnóstico de microfonia.
        """

        return self._analyzer.analyze(mixer)


