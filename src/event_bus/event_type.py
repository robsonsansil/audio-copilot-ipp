"""
Tipos de
eventos do
Event Bus.

I-100.8
"""

from enum import (
    Enum,
)


class EventType(
    Enum,
):
    """
    Tipos de
    eventos do
    Audio Copilot.
    """

    #
    # Console
    #

    CONSOLE_CONNECTED = (
        "console_connected"
    )

    CONSOLE_DISCONNECTED = (
        "console_disconnected"
    )

    CONSOLE_SYNCHRONIZED = (
        "console_synchronized"
    )

    #
    # Canais
    #

    GAIN_CHANGED = (
        "gain_changed"
    )

    MUTE_CHANGED = (
        "mute_changed"
    )

    EQ_CHANGED = (
        "eq_changed"
    )

    COMPRESSOR_CHANGED = (
        "compressor_changed"
    )

    PHANTOM_CHANGED = (
        "phantom_changed"
    )

    HPF_CHANGED = (
        "hpf_changed"
    )

    LPF_CHANGED = (
        "lpf_changed"
    )

    #
    # Barramentos
    #

    AUX_CHANGED = (
        "aux_changed"
    )

    FX_CHANGED = (
        "fx_changed"
    )

    MATRIX_CHANGED = (
        "matrix_changed"
    )

    MAIN_LR_CHANGED = (
        "main_lr_changed"
    )

    #
    # Monitoramento
    #

    CLIPPING_DETECTED = (
        "clipping_detected"
    )

    FEEDBACK_DETECTED = (
        "feedback_detected"
    )

    OVERLOAD_DETECTED = (
        "overload_detected"
    )

    SIGNAL_LOST = (
        "signal_lost"
    )

    SILENCE_DETECTED = (
        "silence_detected"
    )

    #
    # Sistema
    #

    SNAPSHOT_LOADED = (
        "snapshot_loaded"
    )

    PRESET_APPLIED = (
        "preset_applied"
    )

    OPERATOR_CHANGED_PARAMETER = (
        "operator_changed_parameter"
    )

    AI_CHANGED_PARAMETER = (
        "ai_changed_parameter"
    )

    #
    # Event Bus
    #

    EVENT_PUBLISHED = (
        "event_published"
    )

    EVENT_DELIVERED = (
        "event_delivered"
    )

    EVENT_DROPPED = (
        "event_dropped"
    )

    EVENT_EXPIRED = (
        "event_expired"
    )

    SUBSCRIBER_REGISTERED = (
        "subscriber_registered"
    )

    SUBSCRIBER_REMOVED = (
        "subscriber_removed"
    )

