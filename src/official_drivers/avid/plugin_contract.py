from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import AVID_METADATA


class AvidPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = AVID_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "AvidPlugin",
]



