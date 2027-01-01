"""
Audio Copilot

I-105.5 — Live Audio Intelligence
Module: Assistance Manager

Coordena todas as assistências inteligentes do
Live Audio Intelligence.

O AssistanceManager não executa alterações na console.

Sua responsabilidade é invocar as assistências
habilitadas e reunir seus resultados.
"""

from __future__ import annotations

from live_audio_intelligence.assistances.smart_aux import SmartAux
from live_audio_intelligence.assistances.smart_compressor import SmartCompressor
from live_audio_intelligence.assistances.smart_eq import SmartEQ
from live_audio_intelligence.assistances.smart_fx import SmartFX
from live_audio_intelligence.assistances.smart_gain import SmartGain
from live_audio_intelligence.assistances.smart_gate import SmartGate
from live_audio_intelligence.assistances.smart_hpf import SmartHPF
from live_audio_intelligence.assistances.smart_lpf import SmartLPF
from live_audio_intelligence.assistances.smart_monitor import SmartMonitor
from live_audio_intelligence.assistances.smart_mute import SmartMute
from live_audio_intelligence.assistances.smart_recovery import SmartRecovery
from live_audio_intelligence.assistances.smart_routing import SmartRouting
from live_audio_intelligence.assistances.smart_unmute import SmartUnmute
from live_audio_intelligence.models.assistance_result import AssistanceResult
from live_audio_intelligence.models.context import Context


class AssistanceManager:
    """
    Coordena todas as assistências inteligentes.

    Cada assistência recebe o mesmo Context e produz
    um AssistanceResult independente.
    """

    def __init__(self) -> None:
        self._assistances = (
            SmartUnmute(),
            SmartMute(),
            SmartGain(),
            SmartHPF(),
            SmartLPF(),
            SmartEQ(),
            SmartCompressor(),
            SmartGate(),
            SmartAux(),
            SmartFX(),
            SmartRouting(),
            SmartRecovery(),
            SmartMonitor(),
        )

    def assist(
        self,
        context: Context,
    ) -> list[AssistanceResult]:
        """
        Executa todas as assistências inteligentes.

        Parameters
        ----------
        context:
            Contexto operacional produzido pelo
            Context Engine.

        Returns
        -------
        list[AssistanceResult]
            Resultados produzidos pelas assistências.
        """

        return [
            assistance.assist(context)
            for assistance in self._assistances
        ]

    @property
    def assistances(self) -> tuple:
        """
        Retorna as assistências registradas.
        """

        return self._assistances

    def __repr__(self) -> str:
        return (
            "AssistanceManager("
            f"assistances={len(self._assistances)})"
        )

