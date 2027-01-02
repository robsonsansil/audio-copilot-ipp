"""
Audio Copilot

Official Driver Plugin
Soundcraft

Discovery Protocol.
"""

from __future__ import annotations

from official_driver_framework.discovery.discovery_protocol import (
    DiscoveryProtocol,
)


class SoundcraftDiscoveryProtocol(
    DiscoveryProtocol,
):
    """
    Protocolo de descoberta da Soundcraft.

    Especialização do DiscoveryProtocol do
    Official Driver Framework.
    """

    pass


__all__ = [
    "SoundcraftDiscoveryProtocol",
]
