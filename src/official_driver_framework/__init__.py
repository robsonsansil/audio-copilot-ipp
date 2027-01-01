"""
Audio Copilot

Official Driver Framework.
"""

from .constants import (
    DEFAULT_PROTOCOL,
    DEFAULT_SUPPORTED_PROTOCOLS,
    DEFAULT_TIMEOUT_SECONDS,
    FRAMEWORK_VERSION,
)
from .connection_info import OfficialConnectionInfo
from .metadata import OfficialDriverMetadata
from .official_capabilities import OfficialCapabilities
from .official_capability import OfficialCapability
from .official_driver_plugin import OfficialDriverPlugin
from .plugin_context import PluginContext

__all__ = [
    "FRAMEWORK_VERSION",
    "DEFAULT_PROTOCOL",
    "DEFAULT_SUPPORTED_PROTOCOLS",
    "DEFAULT_TIMEOUT_SECONDS",
    "OfficialDriverMetadata",
    "OfficialDriverPlugin",
    "OfficialConnectionInfo",
    "PluginContext",
    "OfficialCapability",
    "OfficialCapabilities",
]


