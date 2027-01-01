"""
Audio Copilot

Testes do
RoutingSnapshot.
"""

from console_snapshot.routing_snapshot import (
    RoutingSnapshot,
)


def test_default_inputs() -> None:
    """
    Deve iniciar sem
    entradas.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.inputs
        == {}
    )


def test_default_outputs() -> None:
    """
    Deve iniciar sem
    saídas.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.outputs
        == {}
    )


def test_default_channel_routes() -> None:
    """
    Deve iniciar sem
    rotas de
    canais.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.channel_routes
        == {}
    )


def test_default_bus_routes() -> None:
    """
    Deve iniciar sem
    rotas de
    buses.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.bus_routes
        == {}
    )


def test_default_fx_routes() -> None:
    """
    Deve iniciar sem
    rotas de FX.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.fx_routes
        == {}
    )


def test_default_matrix_routes() -> None:
    """
    Deve iniciar sem
    rotas de
    matrix.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.matrix_routes
        == {}
    )


def test_default_monitor_routes() -> None:
    """
    Deve iniciar sem
    rotas de
    monitores.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.monitor_routes
        == {}
    )


def test_default_aux_routes() -> None:
    """
    Deve iniciar sem
    rotas de AUX.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.aux_routes
        == {}
    )


def test_default_dca_routes() -> None:
    """
    Deve iniciar sem
    rotas de DCA.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.dca_routes
        == {}
    )


def test_default_mute_groups() -> None:
    """
    Deve iniciar sem
    grupos de
    mute.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.mute_groups
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    routing = (
        RoutingSnapshot()
    )

    assert (
        routing.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve aceitar
    valores
    personalizados.
    """

    routing = (
        RoutingSnapshot(
            inputs={
                "Mic1": "CH01",
            },
            outputs={
                "LR": "Main",
            },
            channel_routes={
                "CH01": "Bus1",
            },
            bus_routes={
                "Bus1": "Out1",
            },
            fx_routes={
                "FX1": "Return1",
            },
            matrix_routes={
                "Matrix1": "Out7",
            },
            monitor_routes={
                "Monitor1": "Aux1",
            },
            aux_routes={
                "Aux1": "Out5",
            },
            dca_routes={
                "DCA1": [
                    "CH01",
                ],
            },
            mute_groups={
                "Mute1": [
                    "CH01",
                ],
            },
            metadata={
                "version": 1,
            },
        )
    )

    assert (
        routing.inputs
        == {
            "Mic1": "CH01",
        }
    )

    assert (
        routing.outputs
        == {
            "LR": "Main",
        }
    )

    assert (
        routing.channel_routes
        == {
            "CH01": "Bus1",
        }
    )

    assert (
        routing.bus_routes
        == {
            "Bus1": "Out1",
        }
    )

    assert (
        routing.fx_routes
        == {
            "FX1": "Return1",
        }
    )

    assert (
        routing.matrix_routes
        == {
            "Matrix1": "Out7",
        }
    )

    assert (
        routing.monitor_routes
        == {
            "Monitor1": "Aux1",
        }
    )

    assert (
        routing.aux_routes
        == {
            "Aux1": "Out5",
        }
    )

    assert (
        routing.dca_routes
        == {
            "DCA1": [
                "CH01",
            ],
        }
    )

    assert (
        routing.mute_groups
        == {
            "Mute1": [
                "CH01",
            ],
        }
    )

    assert (
        routing.metadata
        == {
            "version": 1,
        }
    )


def test_reset() -> None:
    """
    Deve limpar todo
    o roteamento.
    """

    routing = (
        RoutingSnapshot()
    )

    routing.inputs[
        "Mic1"
    ] = "CH01"

    routing.outputs[
        "LR"
    ] = "Main"

    routing.channel_routes[
        "CH01"
    ] = "Bus1"

    routing.bus_routes[
        "Bus1"
    ] = "Out1"

    routing.fx_routes[
        "FX1"
    ] = "Return1"

    routing.matrix_routes[
        "Matrix1"
    ] = "Out7"

    routing.monitor_routes[
        "Monitor1"
    ] = "Aux1"

    routing.aux_routes[
        "Aux1"
    ] = "Out5"

    routing.dca_routes[
        "DCA1"
    ] = [
        "CH01",
    ]

    routing.mute_groups[
        "Mute1"
    ] = [
        "CH01",
    ]

    routing.metadata[
        "test"
    ] = True

    routing.reset()

    assert (
        routing.inputs
        == {}
    )

    assert (
        routing.outputs
        == {}
    )

    assert (
        routing.channel_routes
        == {}
    )

    assert (
        routing.bus_routes
        == {}
    )

    assert (
        routing.fx_routes
        == {}
    )

    assert (
        routing.matrix_routes
        == {}
    )

    assert (
        routing.monitor_routes
        == {}
    )

    assert (
        routing.aux_routes
        == {}
    )

    assert (
        routing.dca_routes
        == {}
    )

    assert (
        routing.mute_groups
        == {}
    )

    assert (
        routing.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    routing = (
        RoutingSnapshot()
    )

    assert isinstance(
        routing,
        RoutingSnapshot,
    )


