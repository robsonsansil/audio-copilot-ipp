"""
Tests for Behringer State Synchronization.
"""

from src.official_drivers.behringer.state_synchronization import (
    BehringerStateSynchronization,
)


def test_default_state():
    """Valida o estado inicial."""

    state = BehringerStateSynchronization()

    assert state.connected is False
    assert state.synchronized is False
    assert state.last_sequence == 0
    assert state.parameters == {}


def test_connect():
    """Conecta a console."""

    state = BehringerStateSynchronization()

    state.connect()

    assert state.connected is True


def test_disconnect():
    """Desconecta a console."""

    state = BehringerStateSynchronization()

    state.connect()
    state.start()
    state.disconnect()

    assert state.connected is False
    assert state.synchronized is False


def test_start_requires_connection():
    """A sincronização só inicia quando conectado."""

    state = BehringerStateSynchronization()

    state.start()

    assert state.synchronized is False

    state.connect()
    state.start()

    assert state.synchronized is True


def test_stop():
    """Interrompe a sincronização."""

    state = BehringerStateSynchronization()

    state.connect()
    state.start()
    state.stop()

    assert state.synchronized is False


def test_update_parameter():
    """Atualiza um parâmetro."""

    state = BehringerStateSynchronization()

    state.update_parameter("/ch/01/mix/fader", 0.75)

    assert (
        state.get_parameter("/ch/01/mix/fader")
        == 0.75
    )
    assert state.last_sequence == 1


def test_update_multiple_parameters():
    """Atualiza vários parâmetros."""

    state = BehringerStateSynchronization()

    state.update_parameter("/ch/01/mix/fader", 0.80)
    state.update_parameter("/ch/01/mix/on", True)
    state.update_parameter("/lr/mix/fader", 0.95)

    assert state.last_sequence == 3
    assert state.parameters == {
        "/ch/01/mix/fader": 0.80,
        "/ch/01/mix/on": True,
        "/lr/mix/fader": 0.95,
    }


def test_get_parameter_default():
    """Retorna valor padrão quando inexistente."""

    state = BehringerStateSynchronization()

    assert (
        state.get_parameter("unknown", "default")
        == "default"
    )


def test_get_parameter_none():
    """Retorna None por padrão."""

    state = BehringerStateSynchronization()

    assert state.get_parameter("unknown") is None


def test_clear():
    """Limpa o estado sincronizado."""

    state = BehringerStateSynchronization()

    state.connect()
    state.start()
    state.update_parameter("/ch/01/mix/fader", 0.50)

    state.clear()

    assert state.parameters == {}
    assert state.last_sequence == 0
    assert state.synchronized is False
    assert state.connected is True


def test_sequence_counter():
    """Sequência deve incrementar a cada atualização."""

    state = BehringerStateSynchronization()

    for i in range(5):
        state.update_parameter(f"param{i}", i)

    assert state.last_sequence == 5


def test_update_existing_parameter():
    """Atualizar um parâmetro existente incrementa a sequência."""

    state = BehringerStateSynchronization()

    state.update_parameter("gain", 10)
    state.update_parameter("gain", 20)

    assert state.get_parameter("gain") == 20
    assert state.last_sequence == 2
