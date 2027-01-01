"""
Testes do
EventDiagnostics.

I-101
"""

from event_engine.event_diagnostics import (
    EventDiagnostics,
)
from event_engine.event_metrics import (
    EventMetrics,
)


def test_create_diagnostics() -> None:
    """
    Deve criar o
    diagnóstico.
    """

    diagnostics = (
        EventDiagnostics()
    )

    assert (
        diagnostics.metrics
        is not None
    )

    assert (
        diagnostics.warnings
        == []
    )

    assert (
        diagnostics.errors
        == []
    )

    assert (
        diagnostics.is_healthy
    )


def test_analyze_empty_metrics() -> None:
    """
    Deve gerar
    avisos quando
    não houver
    processamento.
    """

    diagnostics = (
        EventDiagnostics()
    )

    diagnostics.analyze()

    assert (
        diagnostics.has_warnings
    )

    assert (
        not diagnostics.has_errors
    )

    assert (
        diagnostics.is_healthy
    )

    assert (
        len(
            diagnostics.warnings
        )
        == 3
    )


def test_analyze_with_activity() -> None:
    """
    Não deve gerar
    avisos quando
    houver atividade.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()

    metrics.register_translation()

    metrics.register_pipeline()

    diagnostics = (
        EventDiagnostics(
            metrics=metrics,
        )
    )

    diagnostics.analyze()

    assert (
        not diagnostics.has_warnings
    )

    assert (
        not diagnostics.has_errors
    )

    assert (
        diagnostics.is_healthy
    )


def test_analyze_with_errors() -> None:
    """
    Deve detectar
    erros.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()

    metrics.register_translation()

    metrics.register_pipeline()

    metrics.register_error()

    diagnostics = (
        EventDiagnostics(
            metrics=metrics,
        )
    )

    diagnostics.analyze()

    assert (
        diagnostics.has_errors
    )

    assert (
        not diagnostics.is_healthy
    )

    assert (
        len(
            diagnostics.errors
        )
        == 1
    )


def test_report() -> None:
    """
    Deve gerar
    relatório.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()

    metrics.register_translation()

    metrics.register_pipeline()

    diagnostics = (
        EventDiagnostics(
            metrics=metrics,
        )
    )

    diagnostics.analyze()

    report = (
        diagnostics.report()
    )

    assert (
        report[
            "healthy"
        ]
        is True
    )

    assert (
        "warnings"
        in report
    )

    assert (
        "errors"
        in report
    )

    assert (
        "metrics"
        in report
    )


def test_clear() -> None:
    """
    Deve limpar os
    diagnósticos.
    """

    diagnostics = (
        EventDiagnostics()
    )

    diagnostics.analyze()

    diagnostics.clear()

    assert (
        diagnostics.warnings
        == []
    )

    assert (
        diagnostics.errors
        == []
    )


def test_report_metrics() -> None:
    """
    Deve exportar
    métricas no
    relatório.
    """

    metrics = (
        EventMetrics()
    )

    metrics.register_event()

    diagnostics = (
        EventDiagnostics(
            metrics=metrics,
        )
    )

    report = (
        diagnostics.report()
    )

    assert (
        report[
            "metrics"
        ][
            "events_generated"
        ]
        == 1
    )


