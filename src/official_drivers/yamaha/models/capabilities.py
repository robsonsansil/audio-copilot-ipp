"""
Audio Copilot

Official Driver Plugin
Yamaha

Capabilities model.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Capabilities:
    """
    Modelo contendo as capacidades suportadas por uma
    console Yamaha.

    Nesta implementaÃ§Ã£o inicial esta classe atua apenas
    como um contÃªiner de recursos suportados.

    Futuramente poderÃ¡ armazenar informaÃ§Ãµes adicionais,
    como quantidade de canais, barramentos, matrizes,
    racks de efeitos, automaÃ§Ã£o, Dante, AES67,
    Gravação multicanal e demais funcionalidades.
    """

    supports_dante: bool = False
    supports_aes67: bool = False
    supports_usb_recording: bool = False
    supports_scene_memory: bool = False
    supports_remote_control: bool = False

    @property
    def has_networking(self) -> bool:
        """
        Indica se a console possui recursos de rede.
        """

        return self.supports_dante or self.supports_aes67

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"dante={self.supports_dante}, "
            f"aes67={self.supports_aes67}, "
            f"usb_recording={self.supports_usb_recording})"
        )



