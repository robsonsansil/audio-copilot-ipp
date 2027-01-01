from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import PRESONUS_METADATA


class PresonusPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = PRESONUS_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "PresonusPlugin",
]



