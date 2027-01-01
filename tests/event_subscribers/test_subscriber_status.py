"""
Testes do
SubscriberStatus.
"""

from event_subscribers.subscriber_status import (
    SubscriberStatus,
)


def test_active_value() -> None:
    """
    Deve possuir
    valor correto.
    """

    assert (
        SubscriberStatus.ACTIVE.value
        == "active"
    )


def test_disabled_value() -> None:
    """
    Deve possuir
    valor correto.
    """

    assert (
        SubscriberStatus.DISABLED.value
        == "disabled"
    )


def test_failed_value() -> None:
    """
    Deve possuir
    valor correto.
    """

    assert (
        SubscriberStatus.FAILED.value
        == "failed"
    )


def test_paused_value() -> None:
    """
    Deve possuir
    valor correto.
    """

    assert (
        SubscriberStatus.PAUSED.value
        == "paused"
    )


def test_is_active() -> None:
    """
    Deve identificar
    assinante ativo.
    """

    assert (
        SubscriberStatus.ACTIVE.is_active
        is True
    )

    assert (
        SubscriberStatus.DISABLED.is_active
        is False
    )


def test_is_disabled() -> None:
    """
    Deve identificar
    assinante
    desabilitado.
    """

    assert (
        SubscriberStatus.DISABLED.is_disabled
        is True
    )

    assert (
        SubscriberStatus.ACTIVE.is_disabled
        is False
    )


def test_is_failed() -> None:
    """
    Deve identificar
    assinante em
    falha.
    """

    assert (
        SubscriberStatus.FAILED.is_failed
        is True
    )

    assert (
        SubscriberStatus.ACTIVE.is_failed
        is False
    )


def test_is_paused() -> None:
    """
    Deve identificar
    assinante
    pausado.
    """

    assert (
        SubscriberStatus.PAUSED.is_paused
        is True
    )

    assert (
        SubscriberStatus.ACTIVE.is_paused
        is False
    )


def test_can_receive_active() -> None:
    """
    Apenas ativo
    recebe eventos.
    """

    assert (
        SubscriberStatus.ACTIVE.can_receive
        is True
    )


def test_can_receive_others() -> None:
    """
    Demais estados
    não recebem
    eventos.
    """

    assert (
        SubscriberStatus.DISABLED.can_receive
        is False
    )

    assert (
        SubscriberStatus.FAILED.can_receive
        is False
    )

    assert (
        SubscriberStatus.PAUSED.can_receive
        is False
    )


def test_is_available_active() -> None:
    """
    Ativo está
    disponível.
    """

    assert (
        SubscriberStatus.ACTIVE.is_available
        is True
    )


def test_is_available_paused() -> None:
    """
    Pausado está
    disponível.
    """

    assert (
        SubscriberStatus.PAUSED.is_available
        is True
    )


def test_is_available_disabled() -> None:
    """
    Desabilitado não
    está disponível.
    """

    assert (
        SubscriberStatus.DISABLED.is_available
        is False
    )


def test_is_available_failed() -> None:
    """
    Falha não está
    disponível.
    """

    assert (
        SubscriberStatus.FAILED.is_available
        is False
    )


def test_total_status() -> None:
    """
    Deve possuir
    quatro estados.
    """

    assert (
        len(
            SubscriberStatus
        )
        == 4
    )


