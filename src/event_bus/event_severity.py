"""
Níveis de
severidade dos
eventos do
Event Bus.

I-100.8
"""

from enum import (
    Enum,
)


class EventSeverity(
    Enum,
):
    """
    Representa a
    severidade de
    um evento.
    """

    TRACE = (
        "trace"
    )

    DEBUG = (
        "debug"
    )

    INFO = (
        "info"
    )

    SUCCESS = (
        "success"
    )

    WARNING = (
        "warning"
    )

    ERROR = (
        "error"
    )

    CRITICAL = (
        "critical"
    )

    FATAL = (
        "fatal"
    )

    @property
    def is_error(
        self,
    ) -> bool:
        """
        Indica se é
        um erro.
        """

        return (
            self
            in (
                EventSeverity.ERROR,
                EventSeverity.CRITICAL,
                EventSeverity.FATAL,
            )
        )

    @property
    def is_warning(
        self,
    ) -> bool:
        """
        Indica se é
        um alerta.
        """

        return (
            self
            == EventSeverity.WARNING
        )

    @property
    def is_success(
        self,
    ) -> bool:
        """
        Indica se é
        sucesso.
        """

        return (
            self
            == EventSeverity.SUCCESS
        )

    @property
    def is_info(
        self,
    ) -> bool:
        """
        Indica se é
        informação.
        """

        return (
            self
            == EventSeverity.INFO
        )

    @property
    def is_debug(
        self,
    ) -> bool:
        """
        Indica se é
        depuração.
        """

        return (
            self
            in (
                EventSeverity.DEBUG,
                EventSeverity.TRACE,
            )
        )

