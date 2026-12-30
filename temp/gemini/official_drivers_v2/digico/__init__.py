"""Exports públicos do plugin oficial da DiGiCo."""

from official_driver_framework.templates.network_plugin import NetworkDriverPlugin

from .constants import (
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_TIMEOUT,
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
)
from .metadata import DIGICO_METADATA, DiGiCoMetadata
from .plugin import DiGiCoPlugin

PLUGIN_CLASS = DiGiCoPlugin
PLUGIN_METADATA = DIGICO_METADATA
PLUGIN_TEMPLATE = NetworkDriverPlugin

__all__ = [
    "DEFAULT_PORT", "DEFAULT_PROTOCOL", "DEFAULT_TIMEOUT", "DIGICO_METADATA",
    "DiGiCoMetadata", "DiGiCoPlugin", "MANUFACTURER", "PLUGIN_CLASS",
    "PLUGIN_ID", "PLUGIN_METADATA", "PLUGIN_NAME", "PLUGIN_TEMPLATE", "PLUGIN_VERSION",
]
