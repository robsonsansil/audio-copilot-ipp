"""
Testes do
EventMetrics.

I-101
"""

from event_engine.event_metrics import (
    EventMetrics,
)


def test_create_metrics() -> None:
    """
    Deve criar as
    métricas.
    """

    metrics = (
        EventMetrics()
    )

    assert (
        metrics.events_generated
        == 0
    )

    assert (
        metrics.translations
        == 0
    )

    assert (
        metrics.pipeline_executions
        == 0
    )

    assert (
        metrics.errors
        == 0
    )

    assert (
        metrics.total_operations
        == 0
    )

    assert (
        not metrics.has_errors
    )


def test_register_event() -> None:
    """
    Deve registrar
    evento.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()

    assert (
        metrics.events_generated
        == 1
    )

    assert (
        metrics.total_operations
        == 1
    )


def test_register_translation() -> None:
    """
    Deve registrar
    tradução.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_translation()

    assert (
        metrics.translations
        == 1
    )

    assert (
        metrics.total_operations
        == 1
    )


def test_register_pipeline() -> None:
    """
    Deve registrar
    execução do
    pipeline.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_pipeline()

    assert (
        metrics.pipeline_executions
        == 1
    )

    assert (
        metrics.total_operations
        == 1
    )


def test_register_error() -> None:
    """
    Deve registrar
    erro.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_error()

    assert (
        metrics.errors
        == 1
    )

    assert (
        metrics.has_errors
    )


def test_total_operations() -> None:
    """
    Deve calcular
    o total de
    operações.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()
    metrics.register_event()

    metrics.register_translation()

    metrics.register_pipeline()

    assert (
        metrics.total_operations
        == 4
    )


def test_to_dict() -> None:
    """
    Deve exportar
    as métricas.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()
    metrics.register_translation()
    metrics.register_pipeline()
    metrics.register_error()

    data = (
        metrics.to_dict()
    )

    assert (
        data[
            "events_generated"
        ]
        == 1
    )

    assert (
        data[
            "translations"
        ]
        == 1
    )

    assert (
        data[
            "pipeline_executions"
        ]
        == 1
    )

    assert (
        data[
            "errors"
        ]
        == 1
    )

    assert (
        data[
            "total_operations"
        ]
        == 3
    )


def test_clear() -> None:
    """
    Deve limpar
    todas as
    métricas.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()
    metrics.register_translation()
    metrics.register_pipeline()
    metrics.register_error()

    metrics.clear()

    assert (
        metrics.events_generated
        == 0
    )

    assert (
        metrics.translations
        == 0
    )

    assert (
        metrics.pipeline_executions
        == 0
    )

    assert (
        metrics.errors
        == 0
    )

    assert (
        metrics.total_operations
        == 0
    )

    assert (
        not metrics.has_errors
    )


