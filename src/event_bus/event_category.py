"""
Categorias de
eventos do
Event Bus.

I-100.8
"""

from enum import (
    Enum,
)


class EventCategory(
    Enum,
):
    """
    Categoria do
    evento publicado
    no Event Bus.
    """

    CONSOLE = (
        "console"
    )

    CHANNEL = (
        "channel"
    )

    BUS = (
        "bus"
    )

    MONITORING = (
        "monitoring"
    )

    SYSTEM = (
        "system"
    )

    AI = (
        "ai"
    )

    AUTOMATION = (
        "automation"
    )

    SNAPSHOT = (
        "snapshot"
    )

    PRESET = (
        "preset"
    )

    METRICS = (
        "metrics"
    )

    HISTORY = (
        "history"
    )

    KNOWLEDGE = (
        "knowledge"
    )

    RECOVERY = (
        "recovery"
    )

    DIAGNOSTIC = (
        "diagnostic"
    )

    PLUGIN = (
        "plugin"
    )

    USER = (
        "user"
    )

    INTERNAL = (
        "internal"
    )

    CUSTOM = (
        "custom"
    )

