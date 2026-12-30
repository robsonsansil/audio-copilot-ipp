"""Exports públicos do plugin oficial da Roland."""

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
from .metadata import ROLAND_METADATA, RolandMetadata
from .plugin import RolandPlugin

PLUGIN_CLASS = RolandPlugin
PLUGIN_METADATA = ROLAND_METADATA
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
    "ROLAND_METADATA",
    "RolandMetadata",
    "RolandPlugin",
]
