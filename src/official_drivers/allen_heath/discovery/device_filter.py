"""
Audio Copilot

Official Driver
Allen & Heath

Device Filter.
"""

from __future__ import annotations

from collections.abc import Iterable


class DeviceFilter:
    """
    Filtra dispositivos descobertos durante o
    processo de descoberta.
    """

    def filter(
        self,
        devices: Iterable[object],
    ) -> list[object]:
        """
        Filtra os dispositivos encontrados.

        Parameters
        ----------
        devices
            Dispositivos encontrados.

        Returns
        -------
        list[object]
            Lista de dispositivos aceitos.
        """
        return list(devices)

    def __call__(
        self,
        devices: Iterable[object],
    ) -> list[object]:
        """
        Permite utilizar a instância como função.
        """
        return self.filter(devices)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}()"
        )


__all__ = [
    "DeviceFilter",
]
