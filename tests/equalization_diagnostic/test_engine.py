"""
Testes para EqualizationEngine.
"""

from equalization_diagnostic.engine import (
    EqualizationEngine,
)
from equalization_diagnostic.analyzer import (
    EqualizationAnalyzer,
)
from equalization_diagnostic.result import (
    EqualizationResult,
)


class DummyChannel:
    """
    Canal fictício para testes.
    """

    pass


def test_engine_creation():
    engine = EqualizationEngine()

    assert engine is not None
    assert isinstance(
        engine.analyzer,
        EqualizationAnalyzer,
    )


def test_engine_exposes_analyzer():
    engine = EqualizationEngine()

    analyzer = engine.analyzer

    assert isinstance(
        analyzer,
        EqualizationAnalyzer,
    )


def test_engine_returns_result():
    engine = EqualizationEngine()

    result = engine.analyze(
        DummyChannel()
    )

    assert isinstance(
        result,
        EqualizationResult,
    )


def test_engine_delegates_to_analyzer():
    engine = EqualizationEngine()

    channel = DummyChannel()

    result = engine.analyze(channel)

    assert isinstance(
        result,
        EqualizationResult,
    )

    assert result.issue_count == 1


