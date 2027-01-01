"""
Audio Copilot 
Recommendation Engine

Responsável por gerar recomendações para os canais da mesa.
"""

from __future__ import annotations

from audio.mixer import Mixer

from recommendations.comparers.compressor import CompressorComparer
from recommendations.comparers.eq import EQComparer
from recommendations.comparers.gate import GateComparer
from recommendations.comparers.hpf import HPFComparer
from recommendations.comparers.phantom import PhantomComparer
from recommendations.comparers.polarity import PolarityComparer
from recommendations.result import RecommendationResult


class RecommendationEngine:
    """
    Motor responsável por gerar recomendações para toda a mesa.
    """

    def __init__(self) -> None:
        """
        Inicializa o motor de recomendações.
        """

        self._comparers = [
            HPFComparer(),
            EQComparer(),
            CompressorComparer(),
            GateComparer(),
            PhantomComparer(),
            PolarityComparer(),
        ]

    def execute(
        self,
        mixer: Mixer,
    ) -> RecommendationResult:
        """
        Executa todos os comparadores.
        """

        result = RecommendationResult()

        for comparer in self._comparers:
            comparer.execute(
                mixer=mixer,
                result=result,
            )

        return result


