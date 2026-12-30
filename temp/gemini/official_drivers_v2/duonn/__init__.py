"""Exports públicos do plugin oficial da Duonn."""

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
from .metadata import DUONN_METADATA, DuonnMetadata
from .plugin import DuonnPlugin

PLUGIN_CLASS = DuonnPlugin
PLUGIN_METADATA = DUONN_METADATA
PLUGIN_TEMPLATE = NetworkDriverPlugin

__all__ = [
    "DEFAULT_PORT",
    "DEFAULT_PROTOCOL",
    "DEFAULT_TIMEOUT",
    "DUONN_METADATA",
    "DuonnMetadata",
    "DuonnPlugin",
    "MANUFACTURER",
    "PLUGIN_CLASS",
    "PLUGIN_ID",
    "PLUGIN_METADATA",
    "PLUGIN_NAME",
    "PLUGIN_TEMPLATE",
    "PLUGIN_VERSION",
]
