"""
Audio Copilot

I-105.2 — Audio Analysis
Component: Audio Analysis

Este componente representa o ponto de entrada do módulo
Audio Analysis do Live Audio Intelligence.

Sua responsabilidade é coordenar a execução dos
analisadores e detectores, recebendo um AudioEvent e
produzindo uma coleção de objetos Evidence.

Este componente não interpreta intenções.

Este componente não toma decisões.

Toda comunicação é realizada exclusivamente através
dos modelos oficiais definidos no I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.audio_analysis.breathing_detector import (
    BreathingDetector,
)
from live_audio_intelligence.audio_analysis.dynamics_analyzer import (
    DynamicsAnalyzer,
)
from live_audio_intelligence.audio_analysis.handling_noise_detector import (
    HandlingNoiseDetector,
)
from live_audio_intelligence.audio_analysis.microphone_movement_detector import (
    MicrophoneMovementDetector,
)
from live_audio_intelligence.audio_analysis.pick_detector import (
    PickDetector,
)
from live_audio_intelligence.audio_analysis.proximity_detector import (
    ProximityDetector,
)
from live_audio_intelligence.audio_analysis.rms_analyzer import (
    RMSAnalyzer,
)
from live_audio_intelligence.audio_analysis.silence_detector import (
    SilenceDetector,
)
from live_audio_intelligence.audio_analysis.spectrum_analyzer import (
    SpectrumAnalyzer,
)
from live_audio_intelligence.audio_analysis.stick_attack_detector import (
    StickAttackDetector,
)
from live_audio_intelligence.audio_analysis.temporal_analyzer import (
    TemporalAnalyzer,
)
from live_audio_intelligence.audio_analysis.transient_analyzer import (
    TransientAnalyzer,
)
from live_audio_intelligence.models.audio_event import AudioEvent
from live_audio_intelligence.models.evidence import Evidence


class AudioAnalysis:
    """
    Coordena todos os componentes do Audio Analysis.

    Recebe um AudioEvent e executa todos os analisadores
    e detectores registrados, retornando uma lista de
    objetos Evidence.

    Este componente apenas coordena o fluxo de análise.

    Nenhuma regra de negócio é aplicada nesta camada.
    """

    def __init__(self) -> None:
        self._analyzers = [
            RMSAnalyzer(),
            SpectrumAnalyzer(),
            TemporalAnalyzer(),
            TransientAnalyzer(),
            DynamicsAnalyzer(),
            BreathingDetector(),
            PickDetector(),
            StickAttackDetector(),
            MicrophoneMovementDetector(),
            SilenceDetector(),
            HandlingNoiseDetector(),
            ProximityDetector(),
        ]

    @property
    def analyzers(self) -> list:
        """
        Lista oficial de analisadores registrados.
        """
        return self._analyzers

    def analyze(self, event: AudioEvent) -> list[Evidence]:
        """
        Executa todos os analisadores.

        Parameters
        ----------
        event:
            Evento recebido do Continuous Monitoring.

        Returns
        -------
        list[Evidence]
            Lista contendo todas as evidências produzidas
            pelos componentes registrados.
        """

        return [
            analyzer.analyze(event)
            for analyzer in self._analyzers
        ]

    def __repr__(self) -> str:
        return (
            f"AudioAnalysis("
            f"analyzers={len(self._analyzers)})"
        )

