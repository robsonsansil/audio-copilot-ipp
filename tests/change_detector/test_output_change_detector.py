"""
Audio Copilot

Testes do
OutputChangeDetector.
"""

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
)
from change_detector.output_change_detector import (
    OutputChangeDetector,
)

from state_synchronizer.change_type import (
    ChangeType,
)


def test_detect_without_changes() -> None:
    """
    Não deve detectar
    alterações.
    """

    detector = (
        OutputChangeDetector()
    )

    previous = {
        "MAIN": 1,
    }

    current = {
        "MAIN": 1,
    }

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


def test_detect_created() -> None:
    """
    Deve detectar uma
    saída criada.
    """

    detector = (
        OutputChangeDetector()
    )

    previous = {}

    current = {
        "MAIN": object(),
    }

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
        == ChangeType.CREATED
    )

    assert (
        change.object_name
        == "MAIN"
    )


def test_detect_removed() -> None:
    """
    Deve detectar uma
    saída removida.
    """

    detector = (
        OutputChangeDetector()
    )

    previous = {
        "MAIN": object(),
    }

    current = {}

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

    assert (
        changes.changes[
            0
        ].change_type
        == ChangeType.REMOVED
    )


def test_detect_updated() -> None:
    """
    Deve detectar uma
    saída alterada.
    """

    detector = (
        OutputChangeDetector()
    )

    previous = {
        "MAIN": 10,
    }

    current = {
        "MAIN": 20,
    }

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
        == 10
    )

    assert (
        change.new_value
        == 20
    )


def test_has_changes_true() -> None:
    """
    Deve indicar que
    houve alteração.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.has_changes(
            {},
            {
                "MAIN": 1,
            },
        )
        is True
    )


def test_has_changes_false() -> None:
    """
    Deve indicar que
    não houve
    alteração.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.has_changes(
            {
                "MAIN": 1,
            },
            {
                "MAIN": 1,
            },
        )
        is False
    )


def test_category() -> None:
    """
    Deve retornar a
    categoria
    OUTPUT.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.category()
        == ChangeCategory.OUTPUT
    )


def test_severity_critical() -> None:
    """
    Deve retornar
    severidade
    crítica.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.severity(
            "main",
        )
        == ChangeSeverity.CRITICAL
    )


def test_severity_high() -> None:
    """
    Deve retornar
    severidade alta.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.severity(
            "streaming",
        )
        == ChangeSeverity.HIGH
    )


def test_severity_medium() -> None:
    """
    Deve retornar
    severidade
    média.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.severity(
            "usb",
        )
        == ChangeSeverity.MEDIUM
    )


def test_severity_low() -> None:
    """
    Deve retornar
    severidade
    baixa.
    """

    detector = (
        OutputChangeDetector()
    )

    assert (
        detector.severity(
            "name",
        )
        == ChangeSeverity.LOW
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    detector = (
        OutputChangeDetector()
    )

    assert isinstance(
        detector,
        OutputChangeDetector,
    )


