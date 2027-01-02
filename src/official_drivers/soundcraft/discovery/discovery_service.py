"""
Audio Copilot

Official Driver Plugin
Soundcraft

Discovery Service.
"""

from __future__ import annotations

from official_driver_framework.discovery.discovery_service import (
    DiscoveryService,
)

from .broadcast import (
    Broadcast,
)
from .device_filter import (
    DeviceFilter,
)
from .scanner import (
    Scanner,
)


class SoundcraftDiscoveryService(
    DiscoveryService,
):
    """
    Serviço de descoberta da Soundcraft.

    Especialização do DiscoveryService do
    Official Driver Framework.
    """

    def __init__(
        self,
        broadcast: Broadcast | None = None,
        device_filter: DeviceFilter | None = None,
        scanner: Scanner | None = None,
    ) -> None:
        """
        Inicializa o serviço de descoberta.
        """
        super().__init__()

        self.broadcast = (
            broadcast
            if broadcast is not None
            else Broadcast()
        )

        self.device_filter = (
            device_filter
            if device_filter is not None
            else DeviceFilter()
        )

        self.scanner = (
            scanner
            if scanner is not None
            else Scanner()
        )


__all__ = [
    "SoundcraftDiscoveryService",
]
