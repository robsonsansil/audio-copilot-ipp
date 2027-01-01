"""
Testes do
SubscriberStatistics.
"""

from event_subscribers.subscriber_statistics import (
    SubscriberStatistics,
)


def test_create_statistics() -> None:
    """
    Deve criar
    estatísticas
    vazias.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.total_events
        == 0
    )

    assert (
        statistics.total_subscribers
        == 0
    )


def test_success_rate_empty() -> None:
    """
    Taxa de sucesso
    sem eventos.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.success_rate
        == 0.0
    )


def test_failure_rate_empty() -> None:
    """
    Taxa de falhas
    sem eventos.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.failure_rate
        == 0.0
    )


def test_ignored_rate_empty() -> None:
    """
    Taxa de eventos
    ignorados sem
    eventos.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.ignored_rate
        == 0.0
    )


def test_active_rate_empty() -> None:
    """
    Taxa de ativos
    sem assinantes.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.active_rate
        == 0.0
    )


def test_availability_rate_empty() -> None:
    """
    Disponibilidade
    sem assinantes.
    """

    statistics = (
        SubscriberStatistics()
    )

    assert (
        statistics.availability_rate
        == 0.0
    )


def test_register_success() -> None:
    """
    Registra
    sucesso.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_success()

    assert (
        statistics.total_events
        == 1
    )

    assert (
        statistics.successful_deliveries
        == 1
    )

    assert (
        statistics.success_rate
        == 100.0
    )


def test_register_failure() -> None:
    """
    Registra
    falha.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_failure()

    assert (
        statistics.total_events
        == 1
    )

    assert (
        statistics.failed_deliveries
        == 1
    )

    assert (
        statistics.failure_rate
        == 100.0
    )


def test_register_ignored() -> None:
    """
    Registra evento
    ignorado.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_ignored()

    assert (
        statistics.total_events
        == 1
    )

    assert (
        statistics.ignored_events
        == 1
    )

    assert (
        statistics.ignored_rate
        == 100.0
    )


def test_success_rate() -> None:
    """
    Calcula taxa
    de sucesso.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_success()
    statistics.register_success()
    statistics.register_failure()

    assert (
        statistics.success_rate
        == (
            2 / 3
        ) * 100
    )


def test_failure_rate() -> None:
    """
    Calcula taxa
    de falhas.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_success()
    statistics.register_failure()
    statistics.register_failure()

    assert (
        statistics.failure_rate
        == (
            2 / 3
        ) * 100
    )


def test_ignored_rate() -> None:
    """
    Calcula taxa
    de ignorados.
    """

    statistics = (
        SubscriberStatistics()
    )

    statistics.register_success()
    statistics.register_ignored()
    statistics.register_ignored()

    assert (
        statistics.ignored_rate
        == (
            2 / 3
        ) * 100
    )


def test_active_rate() -> None:
    """
    Calcula taxa
    de ativos.
    """

    statistics = (
        SubscriberStatistics(
            total_subscribers=10,
            active_subscribers=8,
        )
    )

    assert (
        statistics.active_rate
        == 80.0
    )


def test_availability_rate() -> None:
    """
    Calcula taxa
    de disponíveis.
    """

    statistics = (
        SubscriberStatistics(
            total_subscribers=10,
            active_subscribers=7,
            paused_subscribers=2,
        )
    )

    assert (
        statistics.availability_rate
        == 90.0
    )


def test_reset() -> None:
    """
    Reinicia todas
    as estatísticas.
    """

    statistics = (
        SubscriberStatistics(
            total_subscribers=5,
            active_subscribers=4,
            disabled_subscribers=1,
        )
    )

    statistics.register_success()
    statistics.register_failure()
    statistics.register_ignored()

    statistics.reset()

    assert (
        statistics.total_subscribers
        == 0
    )

    assert (
        statistics.active_subscribers
        == 0
    )

    assert (
        statistics.disabled_subscribers
        == 0
    )

    assert (
        statistics.failed_subscribers
        == 0
    )

    assert (
        statistics.paused_subscribers
        == 0
    )

    assert (
        statistics.total_events
        == 0
    )

    assert (
        statistics.successful_deliveries
        == 0
    )

    assert (
        statistics.failed_deliveries
        == 0
    )

    assert (
        statistics.ignored_events
        == 0
    )


