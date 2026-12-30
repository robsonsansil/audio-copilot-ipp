"""
Testes para AllenHeathStateSynchronization.
"""

from src.official_drivers.allen_heath.metadata import (
    ALLEN_HEATH_METADATA,
)
from src.official_drivers.allen_heath.state_synchronization import (
    AllenHeathStateSynchronization,
)


def test_should_create_state_synchronization() -> None:
    sync = AllenHeathStateSynchronization()

    assert sync is not None


def test_should_return_plugin_name() -> None:
    sync = AllenHeathStateSynchronization()

    assert sync.plugin_name == ALLEN_HEATH_METADATA.plugin_name


def test_should_return_manufacturer() -> None:
    sync = AllenHeathStateSynchronization()

    assert sync.manufacturer == ALLEN_HEATH_METADATA.manufacturer


def test_should_start_not_synchronized() -> None:
    sync = AllenHeathStateSynchronization()

    assert sync.synchronized is False


def test_should_synchronize() -> None:
    sync = AllenHeathStateSynchronization()

    sync.synchronize()

    assert sync.synchronized is True


def test_should_reset_synchronization() -> None:
    sync = AllenHeathStateSynchronization()

    sync.synchronize()
    sync.reset()

    assert sync.synchronized is False


def test_should_have_expected_repr() -> None:
    sync = AllenHeathStateSynchronization()

    text = repr(sync)

    assert sync.__class__.__name__ in text
    assert ALLEN_HEATH_METADATA.manufacturer in text
    assert str(sync.synchronized) in text
