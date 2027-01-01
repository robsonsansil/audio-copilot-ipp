"""
Audio Copilot 
Feedback Analyzer

Responsável pela análise de risco de microfonia.
"""

from __future__ import annotations

from audio.mixer import Mixer

from feedback.result import FeedbackResult


class FeedbackAnalyzer:
    """
    Executa a análise de risco de microfonia.
    """

    def analyze(
        self,
        mixer: Mixer,
    ) -> FeedbackResult:
        """
        Analisa a mesa de som e produz um
        diagnóstico de risco de microfonia.
        """

        result = FeedbackResult()

        for channel in mixer.channels:
            self._analyze_channel(
                channel,
                result,
            )

        return result

    def _analyze_channel(
        self,
        channel,
        result: FeedbackResult,
    ) -> None:
        """
        Analisa um canal individual.

        Nesta primeira versão da I-086 ainda não
        existe lógica de diagnóstico. Ela será
        implementada nas próximas etapas da Sprint.
        """

        return


