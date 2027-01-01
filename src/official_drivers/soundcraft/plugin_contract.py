from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import SOUNDCRAFT_METADATA


class SoundcraftPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = SOUNDCRAFT_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "SoundcraftPlugin",
]



