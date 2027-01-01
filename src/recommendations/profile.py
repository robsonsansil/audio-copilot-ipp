"""
Audio Copilot 
Recommendation Profile

Representa um perfil de recomendação para um tipo de canal.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from audio.aux_send import AuxSend
from audio.eq import Equalizer


@dataclass(slots=True)
class RecommendationProfile:
    """
    Perfil de recomendações para um tipo de canal.
    """

    name: str

    # ------------------------------------------------------------------
    # Filtros
    # ------------------------------------------------------------------

    hpf_enabled: bool = False
    hpf_frequency: float | None = None

    lpf_enabled: bool = False
    lpf_frequency: float | None = None

    # ------------------------------------------------------------------
    # Equalizador
    # ------------------------------------------------------------------

    eq_enabled: bool = True
    eq: Equalizer = field(default_factory=Equalizer)

    # ------------------------------------------------------------------
    # Gate
    # ------------------------------------------------------------------

    gate_enabled: bool = False

    # ------------------------------------------------------------------
    # Compressor
    # ------------------------------------------------------------------

    compressor_enabled: bool = False

    # ------------------------------------------------------------------
    # Phantom Power
    # ------------------------------------------------------------------

    phantom_enabled: bool = False

    # ------------------------------------------------------------------
    # Polaridade
    # ------------------------------------------------------------------

    polarity_inverted: bool = False

    # ------------------------------------------------------------------
    # Envios AUX
    # ------------------------------------------------------------------

    aux_sends: list[AuxSend] = field(
        default_factory=list
    )

    # ------------------------------------------------------------------
    # Observações
    # ------------------------------------------------------------------

    notes: str = ""


