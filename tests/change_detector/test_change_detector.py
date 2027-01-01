"""
Audio Copilot

Testes do
ChangeDetector.
"""

from change_detector.bus_change_detector import (
    BusChangeDetector,
)
from change_detector.change_detector import (
    ChangeDetector,
)
from change_detector.channel_change_detector import (
    ChannelChangeDetector,
)
from change_detector.processing_change_detector import (
    ProcessingChangeDetector,
)
from change_detector.routing_change_detector import (
    RoutingChangeDetector,
)

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
)


def test_default_detectors() -> None:
    """
    Deve criar todos
    os detectores.
    """

    detector = (
        ChangeDetector()
    )

    assert isinstance(
        detector.channel_detector,
        ChannelChangeDetector,
    )

    assert isinstance(
        detector.bus_detector,
        BusChangeDetector,
    )

    assert isinstance(
        detector.processing_detector,
        ProcessingChangeDetector,
    )

    assert isinstance(
        detector.routing_detector,
        RoutingChangeDetector,
    )


def test_detect_without_changes() -> None:
    """
    Não deve detectar
    alterações.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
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
        detector.has_changes(
            previous,
            current,
        )
        is False
    )


def test_detect_channel_change() -> None:
    """
    Deve detectar uma
    alteração em
    canal.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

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


def test_detect_bus_change() -> None:
    """
    Deve detectar uma
    alteração em
    barramento.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.buses[
        "AUX1"
    ] = object()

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


def test_detect_processing_change() -> None:
    """
    Deve detectar uma
    alteração em
    processamento.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.processors[
        "FX1"
    ] = object()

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


def test_detect_routing_change() -> None:
    """
    Deve detectar uma
    alteração em
    roteamento.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.routing.inputs[
        "CH01"
    ] = "INPUT1"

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


def test_detect_multiple_changes() -> None:
    """
    Deve detectar
    alterações em
    múltiplas áreas.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    current.buses[
        "AUX1"
    ] = object()

    current.processors[
        "FX1"
    ] = object()

    current.routing.inputs[
        "CH01"
    ] = "INPUT1"

    changes = (
        detector.detect(
            previous,
            current,
        )
    )

    assert (
        changes.total_changes
        == 4
    )


def test_has_changes_true() -> None:
    """
    Deve indicar que
    existem
    alterações.
    """

    detector = (
        ChangeDetector()
    )

    previous = (
        ConsoleSnapshot()
    )

    current = (
        ConsoleSnapshot()
    )

    current.channels[
        "CH01"
    ] = object()

    assert (
        detector.has_changes(
            previous,
            current,
        )
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    detector = (
        ChangeDetector()
    )

    assert isinstance(
        detector,
        ChangeDetector,
    )


