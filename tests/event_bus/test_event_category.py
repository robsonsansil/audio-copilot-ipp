"""
Testes do
EventCategory.
"""

from event_bus.event_category import (
    EventCategory,
)


def test_console() -> None:
    """
    Deve possuir
    categoria
    Console.
    """

    assert (
        EventCategory.CONSOLE.value
        == "console"
    )


def test_channel() -> None:
    """
    Deve possuir
    categoria
    Channel.
    """

    assert (
        EventCategory.CHANNEL.value
        == "channel"
    )


def test_bus() -> None:
    """
    Deve possuir
    categoria
    Bus.
    """

    assert (
        EventCategory.BUS.value
        == "bus"
    )


def test_monitoring() -> None:
    """
    Deve possuir
    categoria
    Monitoring.
    """

    assert (
        EventCategory.MONITORING.value
        == "monitoring"
    )


def test_system() -> None:
    """
    Deve possuir
    categoria
    System.
    """

    assert (
        EventCategory.SYSTEM.value
        == "system"
    )


def test_ai() -> None:
    """
    Deve possuir
    categoria
    AI.
    """

    assert (
        EventCategory.AI.value
        == "ai"
    )


def test_automation() -> None:
    """
    Deve possuir
    categoria
    Automation.
    """

    assert (
        EventCategory.AUTOMATION.value
        == "automation"
    )


def test_snapshot() -> None:
    """
    Deve possuir
    categoria
    Snapshot.
    """

    assert (
        EventCategory.SNAPSHOT.value
        == "snapshot"
    )


def test_preset() -> None:
    """
    Deve possuir
    categoria
    Preset.
    """

    assert (
        EventCategory.PRESET.value
        == "preset"
    )


def test_metrics() -> None:
    """
    Deve possuir
    categoria
    Metrics.
    """

    assert (
        EventCategory.METRICS.value
        == "metrics"
    )


def test_history() -> None:
    """
    Deve possuir
    categoria
    History.
    """

    assert (
        EventCategory.HISTORY.value
        == "history"
    )


def test_knowledge() -> None:
    """
    Deve possuir
    categoria
    Knowledge.
    """

    assert (
        EventCategory.KNOWLEDGE.value
        == "knowledge"
    )


def test_recovery() -> None:
    """
    Deve possuir
    categoria
    Recovery.
    """

    assert (
        EventCategory.RECOVERY.value
        == "recovery"
    )


def test_diagnostic() -> None:
    """
    Deve possuir
    categoria
    Diagnostic.
    """

    assert (
        EventCategory.DIAGNOSTIC.value
        == "diagnostic"
    )


def test_plugin() -> None:
    """
    Deve possuir
    categoria
    Plugin.
    """

    assert (
        EventCategory.PLUGIN.value
        == "plugin"
    )


def test_user() -> None:
    """
    Deve possuir
    categoria
    User.
    """

    assert (
        EventCategory.USER.value
        == "user"
    )


def test_internal() -> None:
    """
    Deve possuir
    categoria
    Internal.
    """

    assert (
        EventCategory.INTERNAL.value
        == "internal"
    )


def test_custom() -> None:
    """
    Deve possuir
    categoria
    Custom.
    """

    assert (
        EventCategory.CUSTOM.value
        == "custom"
    )


def test_total_categories() -> None:
    """
    Deve possuir
    todas as
    categorias.
    """

    assert (
        len(
            EventCategory
        )
        == 18
    )


