from official_driver_framework.metadata import OfficialDriverMetadata
from official_driver_framework.templates.manufacturer_plugin import (
    ManufacturerPlugin,
)

from .metadata import SSL_METADATA


class SslPlugin(ManufacturerPlugin):
    def __init__(
        self,
        metadata: OfficialDriverMetadata = SSL_METADATA,
    ) -> None:
        super().__init__(metadata=metadata)


__all__ = [
    "SslPlugin",
]



