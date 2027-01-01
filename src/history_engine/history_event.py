"""
Audio Copilot

History Event.

Define todos os tipos
de eventos que podem
ser registrados pelo
History Engine.
"""

from __future__ import annotations

from enum import StrEnum


class HistoryEvent(
    StrEnum,
):
    """
    Eventos do
    histórico.
    """

    # =====================================
    # Canal
    # =====================================

    GAIN_CHANGED = (
        "gain_changed"
    )

    FADER_CHANGED = (
        "fader_changed"
    )

    MUTE_CHANGED = (
        "mute_changed"
    )

    SOLO_CHANGED = (
        "solo_changed"
    )

    PAN_CHANGED = (
        "pan_changed"
    )

    POLARITY_CHANGED = (
        "polarity_changed"
    )

    PHANTOM_CHANGED = (
        "phantom_changed"
    )

    DELAY_CHANGED = (
        "delay_changed"
    )

    # =====================================
    # Equalização
    # =====================================

    EQ_CHANGED = (
        "eq_changed"
    )

    HPF_CHANGED = (
        "hpf_changed"
    )

    LPF_CHANGED = (
        "lpf_changed"
    )

    # =====================================
    # Dinâmica
    # =====================================

    GATE_CHANGED = (
        "gate_changed"
    )

    COMPRESSOR_CHANGED = (
        "compressor_changed"
    )

    LIMITER_CHANGED = (
        "limiter_changed"
    )

    DEESSER_CHANGED = (
        "deesser_changed"
    )

    # =====================================
    # Auxiliares
    # =====================================

    AUX_CHANGED = (
        "aux_changed"
    )

    AUX_SEND_CHANGED = (
        "aux_send_changed"
    )

    FX_SEND_CHANGED = (
        "fx_send_changed"
    )

    # =====================================
    # Presets
    # =====================================

    PRESET_CREATED = (
        "preset_created"
    )

    PRESET_UPDATED = (
        "preset_updated"
    )

    PRESET_DELETED = (
        "preset_deleted"
    )

    PRESET_LOADED = (
        "preset_loaded"
    )

    PRESET_SAVED = (
        "preset_saved"
    )

    # =====================================
    # Snapshots
    # =====================================

    SNAPSHOT_CREATED = (
        "snapshot_created"
    )

    SNAPSHOT_UPDATED = (
        "snapshot_updated"
    )

    SNAPSHOT_RESTORED = (
        "snapshot_restored"
    )

    SNAPSHOT_DELETED = (
        "snapshot_deleted"
    )

    # =====================================
    # Sistema
    # =====================================

    SYSTEM_STARTED = (
        "system_started"
    )

    SYSTEM_STOPPED = (
        "system_stopped"
    )

    SYSTEM_CONNECTED = (
        "system_connected"
    )

    SYSTEM_DISCONNECTED = (
        "system_disconnected"
    )

    # =====================================
    # Dispositivos
    # =====================================

    DEVICE_CONNECTED = (
        "device_connected"
    )

    DEVICE_DISCONNECTED = (
        "device_disconnected"
    )

    # =====================================
    # Automação
    # =====================================

    AUTOMATION_STARTED = (
        "automation_started"
    )

    AUTOMATION_EXECUTED = (
        "automation_executed"
    )

    AUTOMATION_FINISHED = (
        "automation_finished"
    )

    # =====================================
    # Inteligência Artificial
    # =====================================

    AI_RECOMMENDATION = (
        "ai_recommendation"
    )

    AI_CORRECTION = (
        "ai_correction"
    )

    AI_DIAGNOSIS = (
        "ai_diagnosis"
    )

    # =====================================
    # Genérico
    # =====================================

    CUSTOM = (
        "custom"
    )

