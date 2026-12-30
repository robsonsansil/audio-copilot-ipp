"""Exports públicos do plugin oficial da Mackie."""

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
from .metadata import MACKIE_METADATA, MackieMetadata
from .plugin import MackiePlugin

PLUGIN_CLASS = MackiePlugin
PLUGIN_METADATA = MACKIE_METADATA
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
    "MACKIE_METADATA",
    "MackieMetadata",
    "MackiePlugin",
]
