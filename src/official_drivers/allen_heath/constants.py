"""
Audio Copilot

Official Driver
Allen & Heath

Constants.
"""

from __future__ import annotations

MANUFACTURER_NAME = "Allen & Heath"

MANUFACTURER_ID = "allen_heath"

PLUGIN_ID = "official.allen_heath"

PLUGIN_NAME = "Allen & Heath Official Driver"

DEFAULT_PORT = 51325

DEFAULT_DISCOVERY_PORT = 51325

DEFAULT_TIMEOUT = 3.0

DEFAULT_ENCODING = "utf-8"

PROTOCOL_NAME = "TCP/IP"

SUPPORTED_TRANSPORTS = (
    "tcp",
)

__all__ = [
    "MANUFACTURER_NAME",
    "MANUFACTURER_ID",
    "PLUGIN_ID",
    "PLUGIN_NAME",
    "DEFAULT_PORT",
    "DEFAULT_DISCOVERY_PORT",
    "DEFAULT_TIMEOUT",
    "DEFAULT_ENCODING",
    "PROTOCOL_NAME",
    "SUPPORTED_TRANSPORTS",
]
