"""
Audio Copilot

Official Driver Plugin
Midas

Tests for state synchronization.
"""

from src.official_drivers.midas.state_synchronization import (
    MidasStateSynchronization,
)


def test_initial_state() -> None:
    """
    Deve iniciar sem parâmetros sincronizados.
    """

    sync = MidasStateSynchronization()

    assert sync.state == {}
    assert sync.parameter_count == 0
    assert sync.is_synchronized is False
    assert sync.last_sync is None


def test_synchronize() -> None:
    """
    Deve sincronizar múltiplos parâmetros.
    """

    sync = MidasStateSynchronization()

    sync.synchronize(
        {
            "gain": 10.0,
            "mute": False,
        }
    )

    assert sync.parameter_count == 2
    assert sync.is_synchronized is True
    assert sync.get("gain") == 10.0
    assert sync.get("mute") is False
    assert sync.last_sync is not None


def test_update_parameter() -> None:
    """
    Deve atualizar um parâmetro individual.
    """

    sync = MidasStateSynchronization()

    sync.update("fader", 0.75)

    assert sync.parameter_count == 1
    assert sync.get("fader") == 0.75
    assert sync.last_sync is not None


def test_get_default_value() -> None:
    """
    Deve retornar o valor padrão quando o parâmetro
    não existir.
    """

    sync = MidasStateSynchronization()

    assert sync.get("pan") is None
    assert sync.get("pan", 0.0) == 0.0


def test_contains() -> None:
    """
    Deve verificar corretamente a existência de um
    parâmetro.
    """

    sync = MidasStateSynchronization()

    sync.update("eq.low", -3.0)

    assert sync.contains("eq.low") is True
    assert sync.contains("eq.high") is False


def test_clear() -> None:
    """
    Deve limpar completamente o estado sincronizado.
    """

    sync = MidasStateSynchronization()

    sync.synchronize(
        {
            "gain": 12,
            "mute": True,
        }
    )

    sync.clear()

    assert sync.state == {}
    assert sync.parameter_count == 0
    assert sync.is_synchronized is False
    assert sync.last_sync is None


def test_repr() -> None:
    """
    Deve gerar uma representação textual da classe.
    """

    sync = MidasStateSynchronization()

    representation = repr(sync)

    assert "MidasStateSynchronization" in representation
    assert "synchronized=False" in representation
    assert "parameters=0" in representation
