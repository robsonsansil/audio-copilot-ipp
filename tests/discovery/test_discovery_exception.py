"""
Audio Copilot 

Testes da
DiscoveryException.
"""

import pytest

from discovery.discovery_exception import (
    DiscoveryException,
)


def test_message() -> None:
    """
    Deve armazenar
    corretamente a
    mensagem da
    exceção.
    """

    message = (
        "Erro durante a descoberta."
    )

    exception = (
        DiscoveryException(
            message,
        )
    )

    assert (
        str(
            exception,
        )
        == message
    )


def test_raise() -> None:
    """
    Deve permitir
    lançar a
    exceção.
    """

    with pytest.raises(
        DiscoveryException,
    ):

        raise (
            DiscoveryException(
                "Falha.",
            )
        )


def test_raise_message() -> None:
    """
    Deve preservar a
    mensagem após o
    lançamento.
    """

    message = (
        "Console não encontrado."
    )

    with pytest.raises(
        DiscoveryException,
    ) as error:

        raise (
            DiscoveryException(
                message,
            )
        )

    assert (
        str(
            error.value,
        )
        == message
    )


def test_is_exception() -> None:
    """
    Deve herdar de
    Exception.
    """

    exception = (
        DiscoveryException(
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
        DiscoveryException(
            "Erro.",
        )
    )

    assert isinstance(
        exception,
        DiscoveryException,
    )


