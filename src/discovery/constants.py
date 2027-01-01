"""
Audio Copilot

Device Discovery Engine

Constants.
"""

MANUFACTURER = "Audio Copilot"

MODULE_NAME = "Device Discovery Engine"

MODULE_VERSION = "1.0.0"

DEFAULT_SCAN_TIMEOUT = 5.0

DEFAULT_DISCOVERY_PORT = 0

DEFAULT_HEARTBEAT_INTERVAL = 5.0

DEFAULT_RECONNECT_INTERVAL = 10.0

DEFAULT_MAX_RECONNECT_ATTEMPTS = 3

DEFAULT_SCAN_INTERVAL = 30.0

DEFAULT_BUFFER_SIZE = 4096

DEFAULT_ENCODING = "utf-8"

SUPPORTED_PROTOCOLS = (
    "UDP Broadcast",
    "UDP Unicast",
    "Multicast",
    "mDNS",
    "SSDP",
    "Manual",
)

SUPPORTED_SCAN_MODES = (
    "manual",
    "automatic",
    "periodic",
    "on_demand",
)




