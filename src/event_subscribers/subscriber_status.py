"""
Status de um
assinante do
Event Bus.

I-100.9
"""

from enum import (
    Enum,
)


class SubscriberStatus(
    Enum,
):
    """
    Estados de um
    assinante.
    """

    ACTIVE = (
        "active"
    )

    DISABLED = (
        "disabled"
    )

    FAILED = (
        "failed"
    )

    PAUSED = (
        "paused"
    )

    @property
    def is_active(
        self,
    ) -> bool:
        """
        Assinante
        ativo.
        """

        return (
            self
            is SubscriberStatus.ACTIVE
        )

    @property
    def is_disabled(
        self,
    ) -> bool:
        """
        Assinante
        desabilitado.
        """

        return (
            self
            is SubscriberStatus.DISABLED
        )

    @property
    def is_failed(
        self,
    ) -> bool:
        """
        Assinante em
        falha.
        """

        return (
            self
            is SubscriberStatus.FAILED
        )

    @property
    def is_paused(
        self,
    ) -> bool:
        """
        Assinante
        pausado.
        """

        return (
            self
            is SubscriberStatus.PAUSED
        )

    @property
    def can_receive(
        self,
    ) -> bool:
        """
        Pode receber
        eventos.
        """

        return (
            self.is_active
        )

    @property
    def is_available(
        self,
    ) -> bool:
        """
        Está
        disponível.
        """

        return (
            self.is_active
            or self.is_paused
        )

