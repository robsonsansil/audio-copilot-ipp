"""
Audio Copilot

Testes do
RoutingChangeDetector.
"""

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.routing_change_detector import (
    RoutingChangeDetector,
)

from console_snapshot.routing_snapshot import (
    RoutingSnapshot,
)

from state_synchronizer.change_type import (
    ChangeType,
)


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    detector = (
        RoutingChangeDetector()
    )

    assert isinstance(
        detector,
        RoutingChangeDetector,
    )


def test_category() -> None:
    """
    Deve retornar a
    categoria correta.
    """

    detector = (
        RoutingChangeDetector()
    )

    assert (
        detector.category()
        == ChangeCategory.ROUTING
    )


def test_detect_without_changes() -> None:
    """
    Não deve detectar
    alterações.
    """

    detector = (
        RoutingChangeDetector()
    )

    previous = (
        RoutingSnapshot()
    )

    current = (
        RoutingSnapshot()
    )

    changes = (
        detector.detect(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 0
    )

    assert (
        changes.has_changes
        is False
    )


def test_detect_created_input() -> None:
    """
    Deve detectar um
    input criado.
    """

    detector = (
        RoutingChangeDetector()
    )

    previous = (
        RoutingSnapshot()
    )

    current = (
        RoutingSnapshot()
    )

    current.inputs[
        "CH01"
    ] = "IN1"

    changes = (
        detector.detect(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    change = (
        changes.changes[0]
    )

    assert (
        change.object_type
        == "routing"
    )

    assert (
        change.object_name
        == "inputs.CH01"
    )

    assert (
        change.change_type
        == ChangeType.CREATED
    )


def test_detect_updated_input() -> None:
    """
    Deve detectar um
    input atualizado.
    """

    detector = (
        RoutingChangeDetector()
    )

    previous = (
        RoutingSnapshot()
    )

    current = (
        RoutingSnapshot()
    )

    previous.inputs[
        "CH01"
    ] = "IN1"

    current.inputs[
        "CH01"
    ] = "IN2"

    changes = (
        detector.detect(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    change = (
        changes.changes[0]
    )

    assert (
        change.change_type
        == ChangeType.UPDATED
    )

    assert (
        change.old_value
        == "IN1"
    )

    assert (
        change.new_value
        == "IN2"
    )


def test_detect_removed_input() -> None:
    """
    Deve detectar um
    input removido.
    """

    detector = (
        RoutingChangeDetector()
    )

    previous = (
        RoutingSnapshot()
    )

    current = (
        RoutingSnapshot()
    )

    previous.inputs[
        "CH01"
    ] = "IN1"

    changes = (
        detector.detect(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 1
    )

    change = (
        changes.changes[0]
    )

    assert (
        change.change_type
        == ChangeType.REMOVED
    )


def test_has_changes_false() -> None:
    """
    Deve indicar que
    não existem
    alterações.
    """

    detector = (
        RoutingChangeDetector()
    )

    assert (
        detector.has_changes(
            RoutingSnapshot(),
            RoutingSnapshot(),
        )
        is False
    )


def test_has_changes_true() -> None:
    """
    Deve indicar que
    existem
    alterações.
    """

    detector = (
        RoutingChangeDetector()
    )

    previous = (
        RoutingSnapshot()
    )

    current = (
        RoutingSnapshot()
    )

    current.outputs[
        "MAIN"
    ] = "OUT1"

    assert (
        detector.has_changes(
            previous,
            current,
        )
        is True
    )


