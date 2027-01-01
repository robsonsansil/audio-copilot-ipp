"""
Audio Copilot

Testes do
ModelSynchronizer.
"""

from state_synchronizer.change_record import (
    ChangeRecord,
)
from state_synchronizer.change_set import (
    ChangeSet,
)
from state_synchronizer.model_synchronizer import (
    ModelSynchronizer,
)


def test_default_values() -> None:
    """
    Deve iniciar sem
    modelo e sem
    alterações.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    assert (
        synchronizer.model
        is None
    )

    assert (
        synchronizer.has_model()
        is False
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )


def test_attach_model() -> None:
    """
    Deve associar um
    modelo.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    model = object()

    synchronizer.attach_model(
        model,
    )

    assert (
        synchronizer.model
        is model
    )

    assert (
        synchronizer.has_model()
        is True
    )


def test_synchronize() -> None:
    """
    Deve registrar o
    último conjunto
    de alterações.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        changes,
    )

    assert (
        synchronizer.last_changes
        is changes
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar as
    alterações.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    changes = (
        ChangeSet()
    )

    changes.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        changes,
    )

    synchronizer.clear()

    assert (
        synchronizer.last_changes
        .total_changes
        == 0
    )


def test_clear_keeps_model() -> None:
    """
    Deve manter o
    modelo após a
    limpeza.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    model = object()

    synchronizer.attach_model(
        model,
    )

    synchronizer.clear()

    assert (
        synchronizer.model
        is model
    )

    assert (
        synchronizer.has_model()
        is True
    )


def test_multiple_synchronizations() -> None:
    """
    Deve substituir o
    conjunto de
    alterações.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    first = (
        ChangeSet()
    )

    second = (
        ChangeSet()
    )

    first.add(
        ChangeRecord(),
    )

    second.add(
        ChangeRecord(),
    )

    second.add(
        ChangeRecord(),
    )

    synchronizer.synchronize(
        first,
    )

    synchronizer.synchronize(
        second,
    )

    assert (
        synchronizer.last_changes
        is second
    )

    assert (
        synchronizer.last_changes
        .total_changes
        == 2
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    synchronizer = (
        ModelSynchronizer()
    )

    assert isinstance(
        synchronizer,
        ModelSynchronizer,
    )


