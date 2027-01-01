from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import BEHRINGER_METADATA


class BehringerPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = BEHRINGER_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "BehringerPlugin",
]



