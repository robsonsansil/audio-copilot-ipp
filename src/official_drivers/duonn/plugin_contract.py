from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import DUONN_METADATA


class DuonnPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = DUONN_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "DuonnPlugin",
]



