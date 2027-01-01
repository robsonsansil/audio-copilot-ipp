"""
Audio Copilot 

Testes do
RouteNode.
"""

import pytest

from routing.route_node import (
    RouteNode,
)

from routing.route_type import (
    RouteType,
)


def create_node() -> RouteNode:
    """
    Cria um nó padrão
    para os testes.
    """

    return RouteNode(
        name="Aux 1",
        route_type=(
            RouteType.AUX
        ),
        enabled=True,
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    node = (
        create_node()
    )

    assert isinstance(
        node,
        RouteNode,
    )


def test_name() -> None:
    """
    Deve armazenar
    corretamente o nome.
    """

    node = (
        create_node()
    )

    assert (
        node.name
        == "Aux 1"
    )


def test_route_type() -> None:
    """
    Deve armazenar
    corretamente o tipo.
    """

    node = (
        create_node()
    )

    assert (
        node.route_type
        == RouteType.AUX
    )


def test_enabled() -> None:
    """
    Deve armazenar
    corretamente o
    estado habilitado.
    """

    node = (
        create_node()
    )

    assert (
        node.enabled
        is True
    )


def test_is_enabled() -> None:
    """
    Deve informar quando
    o nó está habilitado.
    """

    node = (
        create_node()
    )

    assert (
        node.is_enabled()
        is True
    )


def test_disabled_node() -> None:
    """
    Deve informar quando
    o nó está desabilitado.
    """

    node = RouteNode(
        name="Aux 2",
        route_type=(
            RouteType.AUX
        ),
        enabled=False,
    )

    assert (
        node.is_enabled()
        is False
    )


def test_immutable() -> None:
    """
    Não deve permitir
    alteração após a
    criação do objeto.
    """

    node = (
        create_node()
    )

    with pytest.raises(
        AttributeError,
    ):
        node.name = "Aux 3"


