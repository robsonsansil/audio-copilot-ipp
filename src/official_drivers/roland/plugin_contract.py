from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import ROLAND_METADATA


class RolandPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = ROLAND_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "RolandPlugin",
]



