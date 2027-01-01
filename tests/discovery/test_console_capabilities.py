"""
Audio Copilot 

Testes do
ConsoleCapabilities.
"""

from discovery.console_capabilities import (
    ConsoleCapabilities,
)


def create_capabilities() -> (
    ConsoleCapabilities
):
    """
    Cria uma instância
    padrão para os
    testes.
    """

    return (
        ConsoleCapabilities(
            channels=24,
            aux_buses=10,
            matrix_buses=4,
            fx_engines=4,
            fx_returns=4,
            usb_channels=32,
            hardware_outputs=10,
            headphone_outputs=1,
            supports_deesser=True,
            supports_gate=True,
            supports_compressor=True,
            supports_eq=True,
            supports_matrix=True,
            supports_usb=True,
            supports_broadcast=True,
            supports_recording=True,
            supports_auto_discovery=True,
        )
    )


def test_channels() -> None:
    """
    Deve armazenar
    corretamente a
    quantidade de
    canais.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.channels
        == 24
    )


def test_aux_buses() -> None:
    """
    Deve armazenar
    corretamente a
    quantidade de
    AUX.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.aux_buses
        == 10
    )


def test_matrix_buses() -> None:
    """
    Deve armazenar
    corretamente a
    quantidade de
    Matrix.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.matrix_buses
        == 4
    )


def test_fx_engines() -> None:
    """
    Deve armazenar
    corretamente a
    quantidade de
    FX.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.fx_engines
        == 4
    )


def test_usb_channels() -> None:
    """
    Deve armazenar
    corretamente a
    quantidade de
    canais USB.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.usb_channels
        == 32
    )


def test_supports_eq() -> None:
    """
    Deve informar
    suporte ao EQ.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_eq
        is True
    )


def test_supports_compressor() -> None:
    """
    Deve informar
    suporte ao
    compressor.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_compressor
        is True
    )


def test_supports_gate() -> None:
    """
    Deve informar
    suporte ao
    Gate.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_gate
        is True
    )


def test_supports_deesser() -> None:
    """
    Deve informar
    suporte ao
    De-Esser.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_deesser
        is True
    )


def test_supports_matrix() -> None:
    """
    Deve informar
    suporte à
    Matrix.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_matrix
        is True
    )


def test_supports_usb() -> None:
    """
    Deve informar
    suporte ao
    USB.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_usb
        is True
    )


def test_supports_broadcast() -> None:
    """
    Deve informar
    suporte ao
    Broadcast.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_broadcast
        is True
    )


def test_supports_recording() -> None:
    """
    Deve informar
    suporte à
    gravação.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_recording
        is True
    )


def test_supports_auto_discovery() -> None:
    """
    Deve informar
    suporte à
    descoberta
    automática.
    """

    capabilities = (
        create_capabilities()
    )

    assert (
        capabilities.supports_auto_discovery
        is True
    )


def test_default_values() -> None:
    """
    Deve possuir
    valores padrão.
    """

    capabilities = (
        ConsoleCapabilities()
    )

    assert (
        capabilities.channels
        == 0
    )

    assert (
        capabilities.aux_buses
        == 0
    )

    assert (
        capabilities.matrix_buses
        == 0
    )

    assert (
        capabilities.fx_engines
        == 0
    )

    assert (
        capabilities.supports_eq
        is False
    )

    assert (
        capabilities.supports_auto_discovery
        is True
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    capabilities = (
        create_capabilities()
    )

    assert isinstance(
        capabilities,
        ConsoleCapabilities,
    )


