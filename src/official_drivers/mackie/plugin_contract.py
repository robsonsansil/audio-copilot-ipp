from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import MACKIE_METADATA


class MackiePlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = MACKIE_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "MackiePlugin",
]



