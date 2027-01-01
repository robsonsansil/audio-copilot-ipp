"""
Testes para EqualizationAnalyzer.
"""

from equalization_diagnostic.analyzer import (
    EqualizationAnalyzer,
)
from equalization_diagnostic.recommendation import (
    EqualizationRecommendation,
)
from equalization_diagnostic.severity import (
    EqualizationSeverity,
)


class DummyChannel:
    """
    Canal sem configuração de equalização.
    """

    pass


class DummyHPF:
    """
    HPF/LPF fictício.
    """

    def __init__(
        self,
        enabled: bool = True,
    ) -> None:
        self.enabled = enabled


class DummyBand:
    """
    Banda fictícia do equalizador.
    """

    def __init__(
        self,
        enabled: bool = True,
        gain: float = 0.0,
        frequency: float = 100.0,
        q: float = 1.0,
    ) -> None:
        self.enabled = enabled
        self.gain = gain
        self.frequency = frequency
        self.q = q


class DummyEqualizer:
    """
    Equalizador fictício.
    """

    def __init__(
        self,
        enabled: bool = True,
        hpf=None,
        lpf=None,
        low=None,
        low_mid=None,
        high_mid=None,
        high=None,
    ) -> None:
        self.enabled = enabled
        self.hpf = hpf
        self.lpf = lpf
        self.low = low
        self.low_mid = low_mid
        self.high_mid = high_mid
        self.high = high


class DummyChannelWithEqualizer:
    """
    Canal contendo um equalizador.
    """

    def __init__(
        self,
        enabled=True,
        hpf=None,
        lpf=None,
        low=None,
        low_mid=None,
        high_mid=None,
        high=None,
    ):
        self.equalizer = DummyEqualizer(
            enabled=enabled,
            hpf=hpf,
            lpf=lpf,
            low=low,
            low_mid=low_mid,
            high_mid=high_mid,
            high=high,
        )


def test_analyzer_creation():
    analyzer = EqualizationAnalyzer()

    assert analyzer is not None


def test_channel_without_equalizer():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannel()
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert (
        issue.title
        == "Equalizador inexistente"
    )

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_EQUALIZER
    )


def test_channel_with_equalizer():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_equalizer_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=False,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Equalizador desabilitado"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_EQUALIZER
    )


def test_equalizer_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_hpf_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=None,
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "HPF inexistente"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_HPF
    )


def test_hpf_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(
                enabled=False,
            ),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "HPF desabilitado"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_HPF
    )


def test_hpf_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_lpf_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=None,
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "LPF inexistente"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_LPF
    )


def test_lpf_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(
                enabled=False,
            ),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "LPF desabilitado"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_LPF
    )


def test_lpf_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_low_band_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=None,
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert (
        issue.title
        == "Banda Low inexistente"
    )

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_low_band_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(
                enabled=False,
            ),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert (
        issue.title
        == "Banda Low desabilitada"
    )

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_low_band_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_low_mid_band_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=None,
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda Low Mid inexistente"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_low_mid_band_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(
                enabled=False,
            ),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda Low Mid desabilitada"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_low_mid_band_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_high_mid_band_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=None,
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda High Mid inexistente"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_high_mid_band_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(
                enabled=False,
            ),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda High Mid desabilitada"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_high_mid_band_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_high_band_not_found():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=None,
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda High inexistente"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_high_band_disabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(
                enabled=False,
            ),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert issue.title == "Banda High desabilitada"

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.REVIEW_EQUALIZATION
    )


def test_high_band_enabled():
    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
            low=DummyBand(),
            low_mid=DummyBand(),
            high_mid=DummyBand(),
            high=DummyBand(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False



