"""
Tests for Official Driver Plugin
Solid State Logic

Capabilities model.
"""

from src.official_drivers.ssl.models.capabilities import (
    Capabilities,
)


def test_default_values():
    """
    Deve criar a classe com todos os recursos desabilitados.
    """

    capabilities = Capabilities()

    assert capabilities.supports_scenes is False
    assert capabilities.supports_vca is False
    assert capabilities.supports_recording is False
    assert capabilities.supports_remote_control is False


def test_has_scenes():
    """
    Deve retornar o estado do suporte a cenas.
    """

    capabilities = Capabilities(supports_scenes=True)

    assert capabilities.has_scenes() is True


def test_has_vca():
    """
    Deve retornar o estado do suporte a VCAs.
    """

    capabilities = Capabilities(supports_vca=True)

    assert capabilities.has_vca() is True


def test_has_recording():
    """
    Deve retornar o estado do suporte Ã  Gravação.
    """

    capabilities = Capabilities(supports_recording=True)

    assert capabilities.has_recording() is True


def test_has_remote_control():
    """
    Deve retornar o estado do suporte ao controle remoto.
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr():
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_scenes=False, "
        "supports_vca=False, "
        "supports_recording=False, "
        "supports_remote_control=False)"
    )


def test_slots():
    """
    Deve utilizar slots.
    """

    capabilities = Capabilities()

    assert hasattr(capabilities, "__slots__")


def test_instance():
    """
    Deve ser possÃ­vel instanciar a classe.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities, Capabilities)

