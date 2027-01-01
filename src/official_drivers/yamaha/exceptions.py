"""
Audio Copilot

Official Driver Plugin
Yamaha

Exceptions.
"""


class YamahaError(Exception):
    """
    Exceção base do Official Driver Plugin da Yamaha.
    """


class YamahaConnectionError(YamahaError):
    """
    Erro relacionado ao estabelecimento ou manutenção
    da conexão com a console Yamaha.
    """


class YamahaProtocolError(YamahaError):
    """
    Erro relacionado ao protocolo de comunicação
    utilizado pelas consoles Yamaha.
    """


class YamahaDiscoveryError(YamahaError):
    """
    Erro relacionado ao processo de descoberta
    de consoles Yamaha.
    """


class YamahaAuthenticationError(YamahaError):
    """
    Erro relacionado ao processo de autenticação
    com a console Yamaha.
    """


class YamahaTimeoutError(YamahaError):
    """
    Erro causado por timeout durante uma operação
    de comunicação.
    """


class YamahaTransportError(YamahaError):
    """
    Erro relacionado à camada de transporte
    do Official Driver Plugin da Yamaha.
    """



