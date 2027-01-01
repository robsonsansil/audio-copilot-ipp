"""
Audio Copilot

Official Driver Plugin
DiGiCo

Tests for capabilities model.
"""

from src.official_drivers.digico.models.capabilities import (
    Capabilities,
)


def test_default_values() -> None:
    """
    Deve criar a classe com todos os recursos desabilitados.
    """

    capabilities = Capabilities()

    assert capabilities.supports_scenes is False
    assert capabilities.supports_dca is False
    assert capabilities.supports_usb_recording is False
    assert capabilities.supports_remote_control is False


def test_has_scenes() -> None:
    """
    Deve retornar o suporte a cenas.
    """

    capabilities = Capabilities(supports_scenes=True)

    assert capabilities.has_scenes() is True


def test_has_dca() -> None:
    """
    Deve retornar o suporte a DCA.
    """

    capabilities = Capabilities(supports_dca=True)

    assert capabilities.has_dca() is True


def test_has_usb_recording() -> None:
    """
    Deve retornar o suporte Ã  Gravação USB.
    """

    capabilities = Capabilities(supports_usb_recording=True)

    assert capabilities.has_usb_recording() is True


def test_has_remote_control() -> None:
    """
    Deve retornar o suporte ao controle remoto.
    """

    capabilities = Capabilities(supports_remote_control=True)

    assert capabilities.has_remote_control() is True


def test_repr() -> None:
    """
    Deve gerar uma representaÃ§Ã£o textual vÃ¡lida.
    """

    capabilities = Capabilities()

    assert repr(capabilities) == (
        "Capabilities("
        "supports_scenes=False, "
        "supports_dca=False, "
        "supports_usb_recording=False, "
        "supports_remote_control=False)"
    )


def test_enable_all_capabilities() -> None:
    """
    Deve permitir habilitar todos os recursos.
    """

    capabilities = Capabilities(
        supports_scenes=True,
        supports_dca=True,
        supports_usb_recording=True,
        supports_remote_control=True,
    )

    assert capabilities.has_scenes() is True
    assert capabilities.has_dca() is True
    assert capabilities.has_usb_recording() is True
    assert capabilities.has_remote_control() is True


def test_supports_scenes_type() -> None:
    """
    supports_scenes deve ser booleano.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities.supports_scenes, bool)


def test_supports_dca_type() -> None:
    """
    supports_dca deve ser booleano.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities.supports_dca, bool)


def test_supports_usb_recording_type() -> None:
    """
    supports_usb_recording deve ser booleano.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities.supports_usb_recording, bool)


def test_supports_remote_control_type() -> None:
    """
    supports_remote_control deve ser booleano.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities.supports_remote_control, bool)


def test_has_methods_return_bool() -> None:
    """
    Todos os mÃ©todos devem retornar bool.
    """

    capabilities = Capabilities()

    assert isinstance(capabilities.has_scenes(), bool)
    assert isinstance(capabilities.has_dca(), bool)
    assert isinstance(capabilities.has_usb_recording(), bool)
    assert isinstance(capabilities.has_remote_control(), bool)


def test_dataclass_fields_exist() -> None:
    """
    Deve possuir todos os atributos esperados.
    """

    capabilities = Capabilities()

    assert hasattr(capabilities, "supports_scenes")
    assert hasattr(capabilities, "supports_dca")
    assert hasattr(capabilities, "supports_usb_recording")
    assert hasattr(capabilities, "supports_remote_control")


def test_independent_capabilities() -> None:
    """
    Cada recurso deve funcionar independentemente.
    """

    capabilities = Capabilities(
        supports_scenes=True,
        supports_dca=False,
        supports_usb_recording=True,
        supports_remote_control=False,
    )

    assert capabilities.has_scenes() is True
    assert capabilities.has_dca() is False
    assert capabilities.has_usb_recording() is True
    assert capabilities.has_remote_control() is False


def test_empty_capabilities() -> None:
    """
    A Configuração padrÃ£o não deve possuir recursos habilitados.
    """

    capabilities = Capabilities()

    assert not any(
        (
            capabilities.has_scenes(),
            capabilities.has_dca(),
            capabilities.has_usb_recording(),
            capabilities.has_remote_control(),
        )
    )

