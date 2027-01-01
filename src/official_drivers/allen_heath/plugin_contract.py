from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import ALLEN_HEATH_METADATA


class AllenHeathPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = ALLEN_HEATH_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "AllenHeathPlugin",
]



