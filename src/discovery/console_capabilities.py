"""
Audio Copilot 

Capacidades do
console.
"""

from dataclasses import (
    dataclass,
)


@dataclass
class ConsoleCapabilities:
    """
    Representa os
    recursos disponíveis
    no console conectado.

    Esta classe abstrai
    as diferenças entre
    fabricantes,
    permitindo que a IA
    trabalhe sobre um
    modelo único.
    """

    channels: int = 0

    aux_buses: int = 0

    matrix_buses: int = 0

    fx_engines: int = 0

    fx_returns: int = 0

    usb_channels: int = 0

    hardware_outputs: int = 0

    headphone_outputs: int = 0

    supports_deesser: bool = (
        False
    )

    supports_gate: bool = (
        False
    )

    supports_compressor: bool = (
        False
    )

    supports_eq: bool = (
        False
    )

    supports_matrix: bool = (
        False
    )

    supports_usb: bool = (
        False
    )

    supports_broadcast: bool = (
        False
    )

    supports_recording: bool = (
        False
    )

    supports_auto_discovery: bool = (
        True
    )

