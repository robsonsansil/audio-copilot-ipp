"""
Audio Copilot

Official Driver Plugin
Yamaha

Exceptions.
"""


class YamahaError(Exception):
    """
    ExceÃ§Ã£o base do Official Driver Plugin da Yamaha.
    """


class YamahaConnectionError(YamahaError):
    """
    Erro relacionado ao estabelecimento ou manutenÃ§Ã£o
    da conexÃ£o com a console Yamaha.
    """


class YamahaProtocolError(YamahaError):
    """
    Erro relacionado ao protocolo de comunicaÃ§Ã£o
    utilizado pelas consoles Yamaha.
    """


class YamahaDiscoveryError(YamahaError):
    """
    Erro relacionado ao processo de descoberta
    de consoles Yamaha.
    """


class YamahaAuthenticationError(YamahaError):
    """
    Erro relacionado ao processo de autenticaÃ§Ã£o
    com a console Yamaha.
    """


class YamahaTimeoutError(YamahaError):
    """
    Erro causado por timeout durante uma operaÃ§Ã£o
    de comunicaÃ§Ã£o.
    """


class YamahaTransportError(YamahaError):
    """
    Erro relacionado Ã  camada de transporte
    do Official Driver Plugin da Yamaha.
    """


