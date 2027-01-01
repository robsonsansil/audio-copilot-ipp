"""
Audio Copilot

Testes do
ChannelChangeDetector.
"""

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
)
from change_detector.channel_change_detector import (
    ChannelChangeDetector,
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
        ChannelChangeDetector()
    )

    previous = {
        "CH01": 1,
    }

    current = {
        "CH01": 1,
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
    canal criado.
    """

    detector = (
        ChannelChangeDetector()
    )

    previous = {}

    current = {
        "CH01": object(),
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
        == "CH01"
    )


def test_detect_removed() -> None:
    """
    Deve detectar um
    canal removido.
    """

    detector = (
        ChannelChangeDetector()
    )

    previous = {
        "CH01": object(),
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
    canal alterado.
    """

    detector = (
        ChannelChangeDetector()
    )

    previous = {
        "CH01": 10,
    }

    current = {
        "CH01": 20,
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
        ChannelChangeDetector()
    )

    assert (
        detector.has_changes(
            {},
            {
                "CH01": 1,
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
        ChannelChangeDetector()
    )

    assert (
        detector.has_changes(
            {
                "CH01": 1,
            },
            {
                "CH01": 1,
            },
        )
        is False
    )


def test_category() -> None:
    """
    Deve retornar a
    categoria
    CHANNEL.
    """

    detector = (
        ChannelChangeDetector()
    )

    assert (
        detector.category()
        == ChangeCategory.CHANNEL
    )


def test_severity_critical() -> None:
    """
    Deve retornar
    severidade
    crítica.
    """

    detector = (
        ChannelChangeDetector()
    )

    assert (
        detector.severity(
            "phantom",
        )
        == ChangeSeverity.CRITICAL
    )


def test_severity_high() -> None:
    """
    Deve retornar
    severidade alta.
    """

    detector = (
        ChannelChangeDetector()
    )

    assert (
        detector.severity(
            "mute",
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
        ChannelChangeDetector()
    )

    assert (
        detector.severity(
            "gain",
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
        ChannelChangeDetector()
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
        ChannelChangeDetector()
    )

    assert isinstance(
        detector,
        ChannelChangeDetector,
    )


