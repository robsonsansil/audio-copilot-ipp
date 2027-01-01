from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import YAMAHA_METADATA


class YamahaPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = YAMAHA_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "YamahaPlugin",
]




