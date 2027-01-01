"""
Testes do ConsoleCapabilities.
"""

from console.console_capabilities import (
    ConsoleCapabilities,
)


def test_default_values() -> None:
    """
    Deve criar um objeto
    com todos os recursos
    desabilitados.
    """

    capabilities = (
        ConsoleCapabilities()
    )

    assert (
        capabilities.supports_snapshot
        is False
    )

    assert (
        capabilities.supports_scenes
        is False
    )

    assert (
        capabilities.supports_websocket
        is False
    )

    assert (
        capabilities.supports_midi
        is False
    )

    assert (
        capabilities.supports_usb_audio
        is False
    )

    assert (
        capabilities.supports_multitrack
        is False
    )

    assert (
        capabilities.supports_dca
        is False
    )

    assert (
        capabilities.supports_matrix
        is False
    )

    assert (
        capabilities.supports_mute_groups
        is False
    )

    assert (
        capabilities.supports_fca
        is False
    )

    assert (
        capabilities.supports_auto_mixer
        is False
    )

    assert (
        capabilities.supports_rta
        is False
    )

    assert (
        capabilities.supports_spectrum_analyzer
        is False
    )

    assert (
        capabilities.supports_remote_control
        is False
    )

    assert (
        capabilities.supports_offline_editor
        is False
    )

    assert (
        capabilities.supports_show_files
        is False
    )


def test_custom_values() -> None:
    """
    Deve permitir configurar
    as capacidades do
    console.
    """

    capabilities = (
        ConsoleCapabilities(
            supports_snapshot=True,
            supports_websocket=True,
            supports_usb_audio=True,
            supports_multitrack=True,
            supports_remote_control=True,
        )
    )

    assert (
        capabilities.supports_snapshot
        is True
    )

    assert (
        capabilities.supports_websocket
        is True
    )

    assert (
        capabilities.supports_usb_audio
        is True
    )

    assert (
        capabilities.supports_multitrack
        is True
    )

    assert (
        capabilities.supports_remote_control
        is True
    )


def test_supports_routing_true() -> None:
    """
    Deve indicar suporte
    a roteamento.
    """

    capabilities = (
        ConsoleCapabilities(
            supports_matrix=True,
        )
    )

    assert (
        capabilities.supports_routing()
        is True
    )


def test_supports_routing_false() -> None:
    """
    Não deve indicar
    suporte a roteamento.
    """

    capabilities = (
        ConsoleCapabilities()
    )

    assert (
        capabilities.supports_routing()
        is False
    )


def test_supports_network_true() -> None:
    """
    Deve indicar suporte
    à comunicação em rede.
    """

    capabilities = (
        ConsoleCapabilities(
            supports_websocket=True,
        )
    )

    assert (
        capabilities.supports_network()
        is True
    )


def test_supports_network_false() -> None:
    """
    Não deve indicar
    suporte à comunicação
    em rede.
    """

    capabilities = (
        ConsoleCapabilities()
    )

    assert (
        capabilities.supports_network()
        is False
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    dois objetos com os
    mesmos valores.
    """

    first = (
        ConsoleCapabilities(
            supports_snapshot=True,
        )
    )

    second = (
        ConsoleCapabilities(
            supports_snapshot=True,
        )
    )

    assert (
        first == second
    )


def test_not_equals() -> None:
    """
    Deve considerar
    diferentes objetos com
    capacidades distintas.
    """

    first = (
        ConsoleCapabilities(
            supports_snapshot=True,
        )
    )

    second = (
        ConsoleCapabilities()
    )

    assert (
        first != second
    )


