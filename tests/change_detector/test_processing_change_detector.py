"""
Audio Copilot

Testes do
ProcessingChangeDetector.
"""

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
)
from change_detector.processing_change_detector import (
    ProcessingChangeDetector,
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
        ProcessingChangeDetector()
    )

    previous = {
        "FX1": 1,
    }

    current = {
        "FX1": 1,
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
    Deve detectar um
    processamento
    criado.
    """

    detector = (
        ProcessingChangeDetector()
    )

    previous = {}

    current = {
        "FX1": object(),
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
        == "FX1"
    )


def test_detect_removed() -> None:
    """
    Deve detectar um
    processamento
    removido.
    """

    detector = (
        ProcessingChangeDetector()
    )

    previous = {
        "FX1": object(),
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
    Deve detectar um
    processamento
    alterado.
    """

    detector = (
        ProcessingChangeDetector()
    )

    previous = {
        "FX1": 10,
    }

    current = {
        "FX1": 20,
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
        ProcessingChangeDetector()
    )

    assert (
        detector.has_changes(
            {},
            {
                "FX1": 1,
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
        ProcessingChangeDetector()
    )

    assert (
        detector.has_changes(
            {
                "FX1": 1,
            },
            {
                "FX1": 1,
            },
        )
        is False
    )


def test_category() -> None:
    """
    Deve retornar a
    categoria
    PROCESSING.
    """

    detector = (
        ProcessingChangeDetector()
    )

    assert (
        detector.category()
        == ChangeCategory.PROCESSING
    )


def test_severity_critical() -> None:
    """
    Deve retornar
    severidade
    crítica.
    """

    detector = (
        ProcessingChangeDetector()
    )

    assert (
        detector.severity(
            "plugin",
        )
        == ChangeSeverity.CRITICAL
    )


def test_severity_high() -> None:
    """
    Deve retornar
    severidade alta.
    """

    detector = (
        ProcessingChangeDetector()
    )

    assert (
        detector.severity(
            "fx",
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
        ProcessingChangeDetector()
    )

    assert (
        detector.severity(
            "insert",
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
        ProcessingChangeDetector()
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
        ProcessingChangeDetector()
    )

    assert isinstance(
        detector,
        ProcessingChangeDetector,
    )


