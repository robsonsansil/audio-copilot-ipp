"""
Audio Copilot 

Testes da classe CompressionAnalyzer.
"""

from compression_diagnostic.analyzer import CompressionAnalyzer
from compression_diagnostic.recommendation import (
    CompressionRecommendation,
)
from compression_diagnostic.severity import CompressionSeverity


class DummyCompressor:
    """
    Compressor fictício utilizado nos testes.
    """

    def __init__(
        self,
        enabled=True,
        threshold=-20,
        ratio=3,
        attack=10,
        release=100,
    ):
        self.enabled = enabled
        self.threshold = threshold
        self.ratio = ratio
        self.attack = attack
        self.release = release


class DummyChannel:
    """
    Canal fictício utilizado nos testes.
    """

    def __init__(self, compressor=None):
        self.compressor = compressor


def test_analyzer_creation():
    analyzer = CompressionAnalyzer()

    assert analyzer is not None


def test_channel_without_compressor():
    analyzer = CompressionAnalyzer()

    result = analyzer.analyze(DummyChannel())

    assert result.has_issues
    assert result.issue_count == 1
    assert (
        result.issues[0].recommendation
        == CompressionRecommendation.CONFIGURE_COMPRESSOR
    )


def test_disabled_compressor():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor(enabled=False)

    result = analyzer.analyze(DummyChannel(compressor))

    assert result.has_issues
    assert result.issues[0].severity == CompressionSeverity.INFO


def test_missing_threshold():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor(threshold=None)

    result = analyzer.analyze(DummyChannel(compressor))

    assert any(
        issue.recommendation
        == CompressionRecommendation.ADJUST_THRESHOLD
        for issue in result.issues
    )


def test_missing_ratio():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor(ratio=None)

    result = analyzer.analyze(DummyChannel(compressor))

    assert any(
        issue.recommendation
        == CompressionRecommendation.ADJUST_RATIO
        for issue in result.issues
    )


def test_missing_attack():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor(attack=None)

    result = analyzer.analyze(DummyChannel(compressor))

    assert any(
        issue.recommendation
        == CompressionRecommendation.ADJUST_ATTACK
        for issue in result.issues
    )


def test_missing_release():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor(release=None)

    result = analyzer.analyze(DummyChannel(compressor))

    assert any(
        issue.recommendation
        == CompressionRecommendation.ADJUST_RELEASE
        for issue in result.issues
    )


def test_valid_configuration():
    analyzer = CompressionAnalyzer()

    compressor = DummyCompressor()

    result = analyzer.analyze(DummyChannel(compressor))

    assert not result.has_issues
    assert result.issue_count == 0


