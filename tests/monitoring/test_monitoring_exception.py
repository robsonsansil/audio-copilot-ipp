"""
Audio Copilot

Testes da
MonitoringException.
"""

import pytest

from monitoring.monitoring_exception import (
    MonitoringException,
)


def test_message() -> None:
    """
    Deve armazenar
    corretamente a
    mensagem.
    """

    message = (
        "Erro de monitoramento."
    )

    exception = (
        MonitoringException(
            message,
        )
    )

    assert (
        str(exception)
        == message
    )


def test_raise_exception() -> None:
    """
    Deve permitir
    lançar a
    exceção.
    """

    with pytest.raises(
        MonitoringException,
    ):
        raise (
            MonitoringException(
                "Erro.",
            )
        )


def test_exception_type() -> None:
    """
    Deve herdar de
    Exception.
    """

    exception = (
        MonitoringException(
            "Erro.",
        )
    )

    assert isinstance(
        exception,
        Exception,
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    exception = (
        MonitoringException(
            "Erro.",
        )
    )

    assert isinstance(
        exception,
        MonitoringException,
    )


