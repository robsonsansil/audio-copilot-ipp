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


class DummyEqualizer:
    """
    Equalizador fictício.
    """

    def __init__(
        self,
        enabled: bool = True,
        hpf=None,
        lpf=None,
    ) -> None:
        self.enabled = enabled
        self.hpf = hpf
        self.lpf = lpf


class DummyChannelWithEqualizer:
    """
    Canal contendo um equalizador.
    """

    def __init__(
        self,
        enabled: bool = True,
        hpf=None,
        lpf=None,
    ) -> None:
        self.equalizer = DummyEqualizer(
            enabled=enabled,
            hpf=hpf,
            lpf=lpf,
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
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_equalizer_disabled():
    """
    Deve gerar uma inconsistência quando o
    equalizador estiver desabilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=False,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
        )
    )

    assert result.issue_count == 1

    issue = result.issues[0]

    assert (
        issue.title
        == "Equalizador desabilitado"
    )

    assert (
        issue.severity
        == EqualizationSeverity.WARNING
    )

    assert (
        issue.recommendation
        == EqualizationRecommendation.ENABLE_EQUALIZER
    )


def test_equalizer_enabled():
    """
    Não deve gerar inconsistências quando o
    equalizador estiver habilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_hpf_not_found():
    """
    Deve gerar uma inconsistência quando
    o HPF não existir.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=None,
            lpf=DummyHPF(),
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
    """
    Deve gerar uma inconsistência quando
    o HPF estiver desabilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(
                enabled=False,
            ),
            lpf=DummyHPF(),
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
    """
    Não deve gerar inconsistências quando
    o HPF estiver habilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(
                enabled=True,
            ),
            lpf=DummyHPF(),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False


def test_lpf_not_found():
    """
    Deve gerar uma inconsistência quando
    o LPF não existir.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=None,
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
    """
    Deve gerar uma inconsistência quando
    o LPF estiver desabilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(
                enabled=False,
            ),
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
    """
    Não deve gerar inconsistências quando
    o LPF estiver habilitado.
    """

    analyzer = EqualizationAnalyzer()

    result = analyzer.analyze(
        DummyChannelWithEqualizer(
            enabled=True,
            hpf=DummyHPF(),
            lpf=DummyHPF(
                enabled=True,
            ),
        )
    )

    assert result.issue_count == 0
    assert result.has_issues is False