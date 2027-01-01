"""
Audio Copilot

Official Driver Framework

Discovery Protocol.
"""

from __future__ import annotations

from typing import Protocol

from official_driver_framework.official_driver_plugin import OfficialDriverPlugin


class DiscoveryProtocol(Protocol):
    """
    Protocol implemented by all discovery providers.
    """

    def discover(
        self,
        package: str,
    ) -> list[OfficialDriverPlugin]:
        """
        Discovers Official Driver Plugins.

        Parameters
        ----------
        package
            Package to scan.

        Returns
        -------
        list[OfficialDriverPlugin]
            Discovered plugins.
        """
        ...


__all__ = [
    "DiscoveryProtocol",
]

