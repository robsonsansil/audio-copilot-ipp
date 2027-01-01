"""
Testes do
HistoryEvent.
"""

from history_engine.history_event import (
    HistoryEvent,
)


def test_gain_changed() -> None:
    """
    Deve possuir
    evento de ganho.
    """

    assert (
        HistoryEvent.GAIN_CHANGED.value
        == "gain_changed"
    )


def test_fader_changed() -> None:
    """
    Deve possuir
    evento de fader.
    """

    assert (
        HistoryEvent.FADER_CHANGED.value
        == "fader_changed"
    )


def test_mute_changed() -> None:
    """
    Deve possuir
    evento de mute.
    """

    assert (
        HistoryEvent.MUTE_CHANGED.value
        == "mute_changed"
    )


def test_solo_changed() -> None:
    """
    Deve possuir
    evento de solo.
    """

    assert (
        HistoryEvent.SOLO_CHANGED.value
        == "solo_changed"
    )


def test_pan_changed() -> None:
    """
    Deve possuir
    evento de pan.
    """

    assert (
        HistoryEvent.PAN_CHANGED.value
        == "pan_changed"
    )


def test_eq_changed() -> None:
    """
    Deve possuir
    evento de EQ.
    """

    assert (
        HistoryEvent.EQ_CHANGED.value
        == "eq_changed"
    )


def test_hpf_changed() -> None:
    """
    Deve possuir
    evento de HPF.
    """

    assert (
        HistoryEvent.HPF_CHANGED.value
        == "hpf_changed"
    )


def test_lpf_changed() -> None:
    """
    Deve possuir
    evento de LPF.
    """

    assert (
        HistoryEvent.LPF_CHANGED.value
        == "lpf_changed"
    )


def test_gate_changed() -> None:
    """
    Deve possuir
    evento de gate.
    """

    assert (
        HistoryEvent.GATE_CHANGED.value
        == "gate_changed"
    )


def test_compressor_changed() -> None:
    """
    Deve possuir
    evento de
    compressor.
    """

    assert (
        HistoryEvent.COMPRESSOR_CHANGED.value
        == "compressor_changed"
    )


def test_aux_changed() -> None:
    """
    Deve possuir
    evento de aux.
    """

    assert (
        HistoryEvent.AUX_CHANGED.value
        == "aux_changed"
    )


def test_snapshot_created() -> None:
    """
    Deve possuir
    evento de
    snapshot.
    """

    assert (
        HistoryEvent.SNAPSHOT_CREATED.value
        == "snapshot_created"
    )


def test_snapshot_restored() -> None:
    """
    Deve possuir
    evento de
    restauração.
    """

    assert (
        HistoryEvent.SNAPSHOT_RESTORED.value
        == "snapshot_restored"
    )


def test_preset_loaded() -> None:
    """
    Deve possuir
    evento de
    carregamento.
    """

    assert (
        HistoryEvent.PRESET_LOADED.value
        == "preset_loaded"
    )


def test_device_connected() -> None:
    """
    Deve possuir
    evento de
    conexão.
    """

    assert (
        HistoryEvent.DEVICE_CONNECTED.value
        == "device_connected"
    )


def test_device_disconnected() -> None:
    """
    Deve possuir
    evento de
    desconexão.
    """

    assert (
        HistoryEvent.DEVICE_DISCONNECTED.value
        == "device_disconnected"
    )


def test_automation_executed() -> None:
    """
    Deve possuir
    evento de
    automação.
    """

    assert (
        HistoryEvent.AUTOMATION_EXECUTED.value
        == "automation_executed"
    )


def test_system_started() -> None:
    """
    Deve possuir
    evento de
    inicialização.
    """

    assert (
        HistoryEvent.SYSTEM_STARTED.value
        == "system_started"
    )


def test_system_stopped() -> None:
    """
    Deve possuir
    evento de
    parada.
    """

    assert (
        HistoryEvent.SYSTEM_STOPPED.value
        == "system_stopped"
    )


def test_custom() -> None:
    """
    Deve possuir
    evento genérico.
    """

    assert (
        HistoryEvent.CUSTOM.value
        == "custom"
    )


def test_total_events() -> None:
    """
    Deve possuir
    diversos eventos.
    """

    assert (
        len(
            HistoryEvent
        )
        >= 30
    )


