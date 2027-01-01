"""
Audio Copilot

Official Driver Plugin
Soundcraft

Device Filter.
"""

from typing import Any


class DeviceFilter:
    """
    Responsável por identificar dispositivos
    pertencentes ao Plugin Oficial da Soundcraft.

    Nesta primeira implementação, a identificação é
    realizada apenas pelo fabricante e modelo do
    equipamento.
    """

    SUPPORTED_MANUFACTURER = "Soundcraft"

    SUPPORTED_FAMILIES = (
        "Ui",
        "Vi",
        "Si",
    )

    SUPPORTED_MODELS = (
        # Ui Series
        "Ui12",
        "Ui16",
        "Ui24",
        "Ui24R",

        # Vi Series
        "Vi1000",
        "Vi2000",
        "Vi3000",
        "Vi5000",
        "Vi7000",

        # Si Series
        "Si Expression",
        "Si Performer",
        "Si Impact",
        "Si Compact",
    )

    def accept(self, device: dict[str, Any]) -> bool:
        """
        Verifica se um dispositivo é suportado.

        Nesta implementação, apenas o fabricante e o
        modelo são utilizados para identificar uma
        console compatível.
        """
        manufacturer = device.get("manufacturer")

        if manufacturer != self.SUPPORTED_MANUFACTURER:
            return False

        model = device.get("model")

        if model not in self.SUPPORTED_MODELS:
            return False

        return True

    def reject(self, device: dict[str, Any]) -> bool:
        """
        Verifica se um dispositivo deve ser rejeitado.
        """
        return not self.accept(device)

    def filter(
        self,
        devices: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """
        Filtra apenas os dispositivos suportados.
        """
        return [
            device
            for device in devices
            if self.accept(device)
        ]

    @property
    def manufacturer(self) -> str:
        """
        Retorna o fabricante suportado.
        """
        return self.SUPPORTED_MANUFACTURER

    @property
    def supported_families(self) -> tuple[str, ...]:
        """
        Retorna as famílias suportadas.

        A família é mantida como metadado do plugin,
        embora não seja utilizada durante o processo
        de descoberta inicial.
        """
        return self.SUPPORTED_FAMILIES

    @property
    def supported_models(self) -> tuple[str, ...]:
        """
        Retorna os modelos suportados.
        """
        return self.SUPPORTED_MODELS

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(manufacturer='{self.manufacturer}')"
        )
