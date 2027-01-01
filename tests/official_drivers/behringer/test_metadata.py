"""
Tests for Behringer Official Driver Plugin metadata.
"""

from src.official_drivers.behringer.metadata import (
    BEHRINGER_METADATA,
    BehringerMetadata,
)


def test_metadata_instance():
    """Metadata deve ser uma instância da classe."""

    assert isinstance(BEHRINGER_METADATA, BehringerMetadata)


def test_plugin_id():
    """Valida o identificador do plugin."""

    assert BEHRINGER_METADATA.plugin_id == "behringer"


def test_manufacturer():
    """Valida o fabricante."""

    assert BEHRINGER_METADATA.manufacturer == "Behringer"


def test_plugin_name():
    """Valida o nome do plugin."""

    assert (
        BEHRINGER_METADATA.plugin_name
        == "Behringer Official Driver Plugin"
    )


def test_version():
    """Valida a versão do plugin."""

    assert BEHRINGER_METADATA.version == "1.0.0"


def test_framework_version():
    """Valida a versão suportada do framework."""

    assert BEHRINGER_METADATA.framework_version == "1.0.0"


def test_description():
    """Valida a descrição."""

    assert "Behringer" in BEHRINGER_METADATA.description
    assert "Official" in BEHRINGER_METADATA.description


def test_website():
    """Valida o website."""

    assert BEHRINGER_METADATA.website == "https://www.behringer.com"


def test_author():
    """Valida o autor."""

    assert BEHRINGER_METADATA.author == "Audio Copilot"


def test_license():
    """Valida a licença."""

    assert BEHRINGER_METADATA.license == "MIT"


def test_supported_families():
    """Valida as famílias suportadas."""

    assert BEHRINGER_METADATA.supported_families == (
        "X32",
    )


def test_supported_models():
    """Valida os modelos suportados."""

    expected = (
        "X32",
        "X32 Compact",
        "X32 Producer",
        "X32 Rack",
        "X32 Core",
    )

    assert BEHRINGER_METADATA.supported_models == expected


def test_model_count():
    """Valida a quantidade de modelos."""

    assert len(BEHRINGER_METADATA.supported_models) == 5


def test_flags():
    """Valida as flags do plugin."""

    assert BEHRINGER_METADATA.official is True
    assert BEHRINGER_METADATA.enabled is True


def test_metadata_is_frozen():
    """Metadata deve ser imutável."""

    try:
        BEHRINGER_METADATA.version = "2.0.0"
        immutable = False
    except Exception:
        immutable = True

    assert immutable
