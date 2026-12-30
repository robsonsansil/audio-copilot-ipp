"""Exports públicos do plugin oficial da Avid."""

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
from .metadata import AVID_METADATA, AvidMetadata
from .plugin import AvidPlugin

PLUGIN_CLASS = AvidPlugin
PLUGIN_METADATA = AVID_METADATA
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
    "AVID_METADATA",
    "AvidMetadata",
    "AvidPlugin",
]
