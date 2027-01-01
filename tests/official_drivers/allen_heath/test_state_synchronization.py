"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for state synchronization.
"""

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)
from src.official_drivers.allen_heath.state_synchronization import (
    AllenHeathStateSynchronization,
)


def test_should_create_state_synchronization() -> None:
    """
    Deve criar a sincronização de estado.
    """

    synchronization = AllenHeathStateSynchronization()

    assert synchronization.metadata is ALLEN_HEATH_METADATA
    assert synchronization.manufacturer == "Allen & Heath"
    assert (
        synchronization.plugin_name
        == "Allen & Heath Official Driver Plugin"
    )
    assert (
        synchronization.plugin_version
        == ALLEN_HEATH_METADATA.version
    )


def test_should_start_not_synchronized() -> None:
    """
    Deve iniciar não sincronizado.
    """

    synchronization = AllenHeathStateSynchronization()

    assert not synchronization.synchronized
    assert not synchronization.is_synchronized()


def test_should_synchronize() -> None:
    """
    Deve sincronizar o estado.
    """

    synchronization = AllenHeathStateSynchronization()

    result = synchronization.synchronize()

    assert result is True
    assert synchronization.synchronized
    assert synchronization.is_synchronized()


def test_should_reset_synchronization() -> None:
    """
    Deve reiniciar a sincronização.
    """

    synchronization = AllenHeathStateSynchronization()

    synchronization.synchronize()
    synchronization.reset()

    assert not synchronization.synchronized
    assert not synchronization.is_synchronized()


def test_repr_contains_main_information() -> None:
    """
    O __repr__ deve conter as principais informações.
    """

    synchronization = AllenHeathStateSynchronization()

    representation = repr(synchronization)

    assert "AllenHeathStateSynchronization" in representation
    assert "Allen & Heath Official Driver Plugin" in representation
    assert "synchronized=False" in representation

