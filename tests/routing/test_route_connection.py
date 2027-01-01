"""
Audio Copilot 

Testes da
RouteConnection.
"""

from routing.route_connection import (
    RouteConnection,
)

from routing.route_node import (
    RouteNode,
)

from routing.route_type import (
    RouteType,
)


def create_connection() -> RouteConnection:
    """
    Cria uma conexão
    padrão para os
    testes.
    """

    return RouteConnection(
        source=RouteNode(
            name="Canal 1",
            route_type=(
                RouteType.AUX
            ),
        ),
        destination=RouteNode(
            name="Main LR",
            route_type=(
                RouteType.MAIN_LR
            ),
        ),
        enabled=True,
    )


def test_source() -> None:
    """
    Deve armazenar
    corretamente a
    origem.
    """

    connection = (
        create_connection()
    )

    assert (
        connection.source.name
        == "Canal 1"
    )


def test_destination() -> None:
    """
    Deve armazenar
    corretamente o
    destino.
    """

    connection = (
        create_connection()
    )

    assert (
        connection.destination.name
        == "Main LR"
    )


def test_enabled() -> None:
    """
    Deve armazenar
    corretamente o
    estado habilitado.
    """

    connection = (
        create_connection()
    )

    assert (
        connection.enabled
        is True
    )


def test_is_enabled() -> None:
    """
    Deve informar quando
    a conexão está
    habilitada.
    """

    connection = (
        create_connection()
    )

    assert (
        connection.is_enabled()
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    connection = (
        create_connection()
    )

    assert isinstance(
        connection,
        RouteConnection,
    )


