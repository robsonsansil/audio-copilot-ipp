"""
Audio Copilot

Testes do
BusChangeDetector.
"""

from change_detector.bus_change_detector import (
    BusChangeDetector,
)
from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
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
        BusChangeDetector()
    )

    previous = {
        "AUX1": 1,
    }

    current = {
        "AUX1": 1,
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
    barramento criado.
    """

    detector = (
        BusChangeDetector()
    )

    previous = {}

    current = {
        "AUX1": object(),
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
        == "AUX1"
    )


def test_detect_removed() -> None:
    """
    Deve detectar um
    barramento
    removido.
    """

    detector = (
        BusChangeDetector()
    )

    previous = {
        "AUX1": object(),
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
    barramento
    alterado.
    """

    detector = (
        BusChangeDetector()
    )

    previous = {
        "AUX1": 10,
    }

    current = {
        "AUX1": 20,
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
        BusChangeDetector()
    )

    assert (
        detector.has_changes(
            {},
            {
                "AUX1": 1,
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
        BusChangeDetector()
    )

    assert (
        detector.has_changes(
            {
                "AUX1": 1,
            },
            {
                "AUX1": 1,
            },
        )
        is False
    )


def test_category() -> None:
    """
    Deve retornar a
    categoria BUS.
    """

    detector = (
        BusChangeDetector()
    )

    assert (
        detector.category()
        == ChangeCategory.BUS
    )


def test_severity_critical() -> None:
    """
    Deve retornar
    severidade
    crítica.
    """

    detector = (
        BusChangeDetector()
    )

    assert (
        detector.severity(
            "main_lr",
        )
        == ChangeSeverity.CRITICAL
    )


def test_severity_high() -> None:
    """
    Deve retornar
    severidade alta.
    """

    detector = (
        BusChangeDetector()
    )

    assert (
        detector.severity(
            "aux",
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
        BusChangeDetector()
    )

    assert (
        detector.severity(
            "fx",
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
        BusChangeDetector()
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
        BusChangeDetector()
    )

    assert isinstance(
        detector,
        BusChangeDetector,
    )


