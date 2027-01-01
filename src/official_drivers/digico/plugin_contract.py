from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import DIGICO_METADATA


class DigicoPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = DIGICO_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "DigicoPlugin",
]



