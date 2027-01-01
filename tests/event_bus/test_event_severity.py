"""
Testes do
EventSeverity.
"""

from event_bus.event_severity import (
    EventSeverity,
)


def test_trace() -> None:
    """
    Deve possuir
    TRACE.
    """

    assert (
        EventSeverity.TRACE.value
        == "trace"
    )


def test_debug() -> None:
    """
    Deve possuir
    DEBUG.
    """

    assert (
        EventSeverity.DEBUG.value
        == "debug"
    )


def test_info() -> None:
    """
    Deve possuir
    INFO.
    """

    assert (
        EventSeverity.INFO.value
        == "info"
    )


def test_success() -> None:
    """
    Deve possuir
    SUCCESS.
    """

    assert (
        EventSeverity.SUCCESS.value
        == "success"
    )


def test_warning() -> None:
    """
    Deve possuir
    WARNING.
    """

    assert (
        EventSeverity.WARNING.value
        == "warning"
    )


def test_error() -> None:
    """
    Deve possuir
    ERROR.
    """

    assert (
        EventSeverity.ERROR.value
        == "error"
    )


def test_critical() -> None:
    """
    Deve possuir
    CRITICAL.
    """

    assert (
        EventSeverity.CRITICAL.value
        == "critical"
    )


def test_fatal() -> None:
    """
    Deve possuir
    FATAL.
    """

    assert (
        EventSeverity.FATAL.value
        == "fatal"
    )


def test_is_error_false() -> None:
    """
    INFO não é
    erro.
    """

    assert (
        EventSeverity.INFO.is_error
        is False
    )


def test_is_error_true() -> None:
    """
    ERROR é
    erro.
    """

    assert (
        EventSeverity.ERROR.is_error
        is True
    )


def test_is_critical_error() -> None:
    """
    CRITICAL é
    erro.
    """

    assert (
        EventSeverity.CRITICAL.is_error
        is True
    )


def test_is_fatal_error() -> None:
    """
    FATAL é
    erro.
    """

    assert (
        EventSeverity.FATAL.is_error
        is True
    )


def test_is_warning() -> None:
    """
    WARNING deve
    ser alerta.
    """

    assert (
        EventSeverity.WARNING.is_warning
        is True
    )


def test_is_warning_false() -> None:
    """
    INFO não é
    alerta.
    """

    assert (
        EventSeverity.INFO.is_warning
        is False
    )


def test_is_success() -> None:
    """
    SUCCESS deve
    ser sucesso.
    """

    assert (
        EventSeverity.SUCCESS.is_success
        is True
    )


def test_is_success_false() -> None:
    """
    INFO não é
    sucesso.
    """

    assert (
        EventSeverity.INFO.is_success
        is False
    )


def test_is_info() -> None:
    """
    INFO deve
    ser informação.
    """

    assert (
        EventSeverity.INFO.is_info
        is True
    )


def test_is_info_false() -> None:
    """
    DEBUG não é
    informação.
    """

    assert (
        EventSeverity.DEBUG.is_info
        is False
    )


def test_is_debug_debug() -> None:
    """
    DEBUG deve
    ser debug.
    """

    assert (
        EventSeverity.DEBUG.is_debug
        is True
    )


def test_is_debug_trace() -> None:
    """
    TRACE deve
    ser debug.
    """

    assert (
        EventSeverity.TRACE.is_debug
        is True
    )


def test_is_debug_false() -> None:
    """
    INFO não é
    debug.
    """

    assert (
        EventSeverity.INFO.is_debug
        is False
    )


def test_total_severities() -> None:
    """
    Deve possuir
    oito níveis.
    """

    assert (
        len(
            EventSeverity
        )
        == 8
    )


