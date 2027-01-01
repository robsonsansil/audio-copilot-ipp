"""
Audio Copilot

Official Driver Plugin
Soundcraft

Device Scanner.
"""

from collections.abc import Iterable
from typing import Any

from .device_filter import DeviceFilter


class Scanner:
    """
    Responsável por coordenar o processo de descoberta
    de consoles Soundcraft.

    Nesta primeira implementação não existe comunicação
    de rede. O Scanner apenas filtra os dispositivos
    encontrados.
    """

    def __init__(self) -> None:
        self._device_filter = DeviceFilter()

    @property
    def device_filter(self) -> DeviceFilter:
        """
        Retorna o filtro de dispositivos.
        """
        return self._device_filter

    def scan(self, devices: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Filtra os dispositivos encontrados durante
        uma descoberta.

        Parameters
        ----------
        devices:
            Lista de dispositivos encontrados.

        Returns
        -------
        list[dict]
            Apenas os dispositivos aceitos pelo filtro.
        """
        return [
            device
            for device in devices
            if self._device_filter.accept(device)
        ]

    def clear(self) -> None:
        """
        Limpa o estado interno do scanner.

        Nesta implementação não existe estado
        persistente.
        """
        return
