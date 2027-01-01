from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import MIDAS_METADATA


class MidasPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = MIDAS_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "MidasPlugin",
]



