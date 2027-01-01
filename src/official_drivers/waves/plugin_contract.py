from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import WAVES_METADATA


class WavesPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = WAVES_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "WavesPlugin",
]



