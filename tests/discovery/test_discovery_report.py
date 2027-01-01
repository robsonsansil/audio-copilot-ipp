"""
Audio Copilot 

Testes do
DiscoveryReport.
"""

from discovery.console_model import (
    ConsoleModel,
)

from discovery.discovery_report import (
    DiscoveryReport,
)


def create_report() -> (
    DiscoveryReport
):
    """
    Cria um relatório
    padrão para os
    testes.
    """

    report = (
        DiscoveryReport(
            console_model=(
                ConsoleModel()
            ),
            duration_ms=125,
            success=True,
        )
    )

    return report


def test_console_model() -> None:
    """
    Deve armazenar
    corretamente o
    ConsoleModel.
    """

    report = (
        create_report()
    )

    assert isinstance(
        report.console_model,
        ConsoleModel,
    )


def test_duration() -> None:
    """
    Deve armazenar
    corretamente a
    duração.
    """

    report = (
        create_report()
    )

    assert (
        report.duration_ms
        == 125
    )


def test_success() -> None:
    """
    Deve armazenar
    corretamente o
    estado de
    sucesso.
    """

    report = (
        create_report()
    )

    assert (
        report.success
        is True
    )


def test_add_warning() -> None:
    """
    Deve adicionar
    um aviso ao
    relatório.
    """

    report = (
        create_report()
    )

    report.add_warning(
        "Aviso de teste",
    )

    assert (
        report.has_warnings()
        is True
    )

    assert (
        len(
            report.warnings,
        )
        == 1
    )


def test_add_error() -> None:
    """
    Deve adicionar
    um erro ao
    relatório.
    """

    report = (
        create_report()
    )

    report.add_error(
        "Erro de teste",
    )

    assert (
        report.has_errors()
        is True
    )

    assert (
        len(
            report.errors,
        )
        == 1
    )

    assert (
        report.success
        is False
    )


def test_is_success() -> None:
    """
    Deve informar
    quando a
    descoberta foi
    bem-sucedida.
    """

    report = (
        create_report()
    )

    assert (
        report.is_success()
        is True
    )


def test_is_not_success() -> None:
    """
    Deve informar
    quando ocorreu
    erro durante a
    descoberta.
    """

    report = (
        create_report()
    )

    report.add_error(
        "Erro",
    )

    assert (
        report.is_success()
        is False
    )


def test_default_values() -> None:
    """
    Deve possuir
    valores padrão.
    """

    report = (
        DiscoveryReport()
    )

    assert isinstance(
        report.console_model,
        ConsoleModel,
    )

    assert (
        report.duration_ms
        == 0
    )

    assert (
        report.success
        is True
    )

    assert (
        report.warnings
        == []
    )

    assert (
        report.errors
        == []
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    report = (
        create_report()
    )

    assert isinstance(
        report,
        DiscoveryReport,
    )


