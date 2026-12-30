"""Exports públicos do plugin oficial da PreSonus."""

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
from .metadata import PRESONUS_METADATA, PreSonusMetadata
from .plugin import PreSonusPlugin

PLUGIN_CLASS = PreSonusPlugin
PLUGIN_METADATA = PRESONUS_METADATA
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
    "PRESONUS_METADATA",
    "PreSonusMetadata",
    "PreSonusPlugin",
]
