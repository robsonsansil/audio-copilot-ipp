"""

Constantes oficiais do Official Driver Framework.



Este mï¿½dulo centraliza os valores padrï¿½o compartilhados por todos os

Official Driver Plugins compatï¿½veis com o Blueprint v2.

"""



from typing import Final



# =============================================================================

# Framework

# =============================================================================



FRAMEWORK_NAME: Final[str] = "Official Driver Framework"

FRAMEWORK_VERSION: Final[str] = "2.0.0"



# =============================================================================

# Contrato

# =============================================================================



FRAMEWORK_CONTRACT_VERSION: Final[int] = 2



# =============================================================================

# Rede

# =============================================================================



DEFAULT_PROTOCOL: Final[str] = "TCP"



DEFAULT_SUPPORTED_PROTOCOLS: Final[tuple[str, ...]] = (

    DEFAULT_PROTOCOL,

)



DEFAULT_TIMEOUT_SECONDS: Final[float] = 5.0



DEFAULT_PORT: Final[int | None] = None



# =============================================================================

# Plugin

# =============================================================================



DEFAULT_PLUGIN_VERSION: Final[str] = "1.0.0"



# =============================================================================

# Logging

# =============================================================================



DEFAULT_LOGGER_NAME: Final[str] = "official_driver_framework"



# =============================================================================

# Estado

# =============================================================================



PLUGIN_STATE_UNLOADED: Final[str] = "unloaded"

PLUGIN_STATE_LOADED: Final[str] = "loaded"



# =============================================================================

# Exports pï¿½blicos

# =============================================================================



__all__ = [

    "DEFAULT_LOGGER_NAME",

    "DEFAULT_PLUGIN_VERSION",

    "DEFAULT_PORT",

    "DEFAULT_PROTOCOL",

    "DEFAULT_SUPPORTED_PROTOCOLS",

    "DEFAULT_TIMEOUT_SECONDS",

    "FRAMEWORK_CONTRACT_VERSION",

    "FRAMEWORK_NAME",

    "FRAMEWORK_VERSION",

    "PLUGIN_STATE_LOADED",

    "PLUGIN_STATE_UNLOADED",

]




