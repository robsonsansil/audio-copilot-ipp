"""
Testes do
EventType.
"""

from event_bus.event_type import (
    EventType,
)


#
# Console
#


def test_console_connected() -> None:
    """
    Console
    conectado.
    """

    assert (
        EventType.CONSOLE_CONNECTED.value
        == "console_connected"
    )


def test_console_disconnected() -> None:
    """
    Console
    desconectado.
    """

    assert (
        EventType.CONSOLE_DISCONNECTED.value
        == "console_disconnected"
    )


def test_console_synchronized() -> None:
    """
    Console
    sincronizado.
    """

    assert (
        EventType.CONSOLE_SYNCHRONIZED.value
        == "console_synchronized"
    )


#
# Canais
#


def test_gain_changed() -> None:
    """
    Ganho alterado.
    """

    assert (
        EventType.GAIN_CHANGED.value
        == "gain_changed"
    )


def test_mute_changed() -> None:
    """
    Mute alterado.
    """

    assert (
        EventType.MUTE_CHANGED.value
        == "mute_changed"
    )


def test_eq_changed() -> None:
    """
    EQ alterada.
    """

    assert (
        EventType.EQ_CHANGED.value
        == "eq_changed"
    )


def test_compressor_changed() -> None:
    """
    Compressor
    alterado.
    """

    assert (
        EventType.COMPRESSOR_CHANGED.value
        == "compressor_changed"
    )


def test_phantom_changed() -> None:
    """
    Phantom
    alterado.
    """

    assert (
        EventType.PHANTOM_CHANGED.value
        == "phantom_changed"
    )


def test_hpf_changed() -> None:
    """
    HPF alterado.
    """

    assert (
        EventType.HPF_CHANGED.value
        == "hpf_changed"
    )


def test_lpf_changed() -> None:
    """
    LPF alterado.
    """

    assert (
        EventType.LPF_CHANGED.value
        == "lpf_changed"
    )


#
# Barramentos
#


def test_aux_changed() -> None:
    """
    AUX alterado.
    """

    assert (
        EventType.AUX_CHANGED.value
        == "aux_changed"
    )


def test_fx_changed() -> None:
    """
    FX alterado.
    """

    assert (
        EventType.FX_CHANGED.value
        == "fx_changed"
    )


def test_matrix_changed() -> None:
    """
    Matrix alterada.
    """

    assert (
        EventType.MATRIX_CHANGED.value
        == "matrix_changed"
    )


def test_main_lr_changed() -> None:
    """
    Main LR
    alterado.
    """

    assert (
        EventType.MAIN_LR_CHANGED.value
        == "main_lr_changed"
    )


#
# Monitoramento
#


def test_clipping_detected() -> None:
    """
    Clipping
    detectado.
    """

    assert (
        EventType.CLIPPING_DETECTED.value
        == "clipping_detected"
    )


def test_feedback_detected() -> None:
    """
    Feedback
    detectado.
    """

    assert (
        EventType.FEEDBACK_DETECTED.value
        == "feedback_detected"
    )


def test_overload_detected() -> None:
    """
    Overload
    detectado.
    """

    assert (
        EventType.OVERLOAD_DETECTED.value
        == "overload_detected"
    )


def test_signal_lost() -> None:
    """
    Perda de
    sinal.
    """

    assert (
        EventType.SIGNAL_LOST.value
        == "signal_lost"
    )


def test_silence_detected() -> None:
    """
    Silêncio
    detectado.
    """

    assert (
        EventType.SILENCE_DETECTED.value
        == "silence_detected"
    )


#
# Sistema
#


def test_snapshot_loaded() -> None:
    """
    Snapshot
    carregado.
    """

    assert (
        EventType.SNAPSHOT_LOADED.value
        == "snapshot_loaded"
    )


def test_preset_applied() -> None:
    """
    Preset
    aplicado.
    """

    assert (
        EventType.PRESET_APPLIED.value
        == "preset_applied"
    )


def test_operator_changed_parameter() -> None:
    """
    Operador
    alterou.
    """

    assert (
        EventType.OPERATOR_CHANGED_PARAMETER.value
        == "operator_changed_parameter"
    )


def test_ai_changed_parameter() -> None:
    """
    IA alterou.
    """

    assert (
        EventType.AI_CHANGED_PARAMETER.value
        == "ai_changed_parameter"
    )


#
# Event Bus
#


def test_event_published() -> None:
    """
    Evento
    publicado.
    """

    assert (
        EventType.EVENT_PUBLISHED.value
        == "event_published"
    )


def test_event_delivered() -> None:
    """
    Evento
    entregue.
    """

    assert (
        EventType.EVENT_DELIVERED.value
        == "event_delivered"
    )


def test_event_dropped() -> None:
    """
    Evento
    descartado.
    """

    assert (
        EventType.EVENT_DROPPED.value
        == "event_dropped"
    )


def test_event_expired() -> None:
    """
    Evento
    expirado.
    """

    assert (
        EventType.EVENT_EXPIRED.value
        == "event_expired"
    )


def test_subscriber_registered() -> None:
    """
    Assinante
    registrado.
    """

    assert (
        EventType.SUBSCRIBER_REGISTERED.value
        == "subscriber_registered"
    )


def test_subscriber_removed() -> None:
    """
    Assinante
    removido.
    """

    assert (
        EventType.SUBSCRIBER_REMOVED.value
        == "subscriber_removed"
    )


def test_total_event_types() -> None:
    """
    Deve possuir
    todos os tipos
    de eventos.
    """

    assert (
        len(
            EventType
        )
        == 29
    )


