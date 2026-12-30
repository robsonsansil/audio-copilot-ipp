"""Exports públicos do plugin oficial da Waves."""

from official_driver_framework.templates.minimal_plugin import MinimalDriverPlugin

from .constants import (
    DEFAULT_PORT,
    DEFAULT_PROTOCOL,
    DEFAULT_TIMEOUT,
    MANUFACTURER,
    PLUGIN_ID,
    PLUGIN_NAME,
    PLUGIN_VERSION,
)
from .metadata import WAVES_METADATA, WavesMetadata
from .plugin import WavesPlugin

PLUGIN_CLASS = WavesPlugin
PLUGIN_METADATA = WAVES_METADATA
PLUGIN_TEMPLATE = MinimalDriverPlugin

__all__ = [
    "DEFAULT_PORT",
    "DEFAULT_PROTOCOL",
    "DEFAULT_TIMEOUT",
    "MANUFACTURER",
    "PLUGIN_CLASS",
    "PLUGIN_ID",
    "PLUGIN_METADATA",
    "PLUGIN_NAME",
    "PLUGIN_TEMPLATE",
    "PLUGIN_VERSION",
    "WAVES_METADATA",
    "WavesMetadata",
    "WavesPlugin",
]
