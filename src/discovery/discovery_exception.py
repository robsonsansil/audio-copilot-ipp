"""
Audio Copilot 

Exceções da
Discovery
Engine.
"""


class DiscoveryException(
    Exception,
):
    """
    Exceção base da
    Discovery Engine.

    Todas as exceções
    relacionadas ao
    processo de
    descoberta do
    console deverão
    herdar desta classe.
    """

    pass


class ConsoleNotConnectedError(
    DiscoveryException,
):
    """
    Lançada quando
    não existe
    comunicação com
    o console.
    """

    pass


class UnsupportedConsoleError(
    DiscoveryException,
):
    """
    Lançada quando
    o fabricante ou
    modelo ainda não
    é suportado pelo
    Audio Copilot.
    """

    pass


class DiscoveryTimeoutError(
    DiscoveryException,
):
    """
    Lançada quando a
    descoberta excede
    o tempo máximo
    permitido.
    """

    pass


class InvalidConsoleStateError(
    DiscoveryException,
):
    """
    Lançada quando
    o estado lido do
    console é
    inconsistente ou
    inválido.
    """

    pass


class ManufacturerAdapterError(
    DiscoveryException,
):
    """
    Lançada quando
    ocorre falha na
    comunicação entre
    a Discovery Engine
    e o adaptador do
    fabricante.
    """

    pass

