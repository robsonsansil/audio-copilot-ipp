"""
Audio Copilot 

Testes da
GraphException.
"""

import pytest

from routing.graph_exception import (
    GraphException,
)


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    exception = (
        GraphException(
            "Erro no grafo.",
        )
    )

    assert isinstance(
        exception,
        GraphException,
    )


def test_inherits_exception() -> None:
    """
    Deve herdar da
    classe Exception.
    """

    exception = (
        GraphException(
            "Erro.",
        )
    )

    assert isinstance(
        exception,
        Exception,
    )


def test_message() -> None:
    """
    Deve armazenar
    corretamente a
    mensagem.
    """

    message = (
        "Erro de teste."
    )

    exception = (
        GraphException(
            message,
        )
    )

    assert (
        str(
            exception,
        )
        == message
    )


def test_raise_exception() -> None:
    """
    Deve permitir o
    lançamento da
    exceção.
    """

    with pytest.raises(
        GraphException,
    ):

        raise GraphException(
            "Falha.",
        )


