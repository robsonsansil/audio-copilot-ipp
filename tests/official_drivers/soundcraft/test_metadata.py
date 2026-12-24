"""
Tests for Soundcraft Official Driver Plugin metadata.
"""

from src.official_drivers.soundcraft.metadata import (
    SOUNDCRAFT_METADATA,
    SoundcraftMetadata,
)


def test_metadata_instance():
    """Metadata deve ser uma instância da classe."""

    assert isinstance(SOUNDCRAFT_METADATA, SoundcraftMetadata)


def test_plugin_id():
    """Valida o identificador do plugin."""

    assert SOUNDCRAFT_METADATA.plugin_id == "soundcraft"


def test_manufacturer():
    """Valida o fabricante."""

    assert SOUNDCRAFT_METADATA.manufacturer == "Soundcraft"


def test_plugin_name():
    """Valida o nome do plugin."""

    assert (
        SOUNDCRAFT_METADATA.plugin_name
        == "Soundcraft Official Driver Plugin"
    )


def test_version():
    """Valida a versão do plugin."""

    assert SOUNDCRAFT_METADATA.version == "1.0.0"


def test_framework_version():
    """Valida a versão suportada do framework."""

    assert SOUNDCRAFT_METADATA.framework_version == "1.0.0"


def test_description():
    """Valida a descrição."""

    assert "Soundcraft" in SOUNDCRAFT_METADATA.description
    assert "Official" in SOUNDCRAFT_METADATA.description


def test_website():
    """Valida o website."""

    assert SOUNDCRAFT_METADATA.website == "https://www.soundcraft.com"


def test_author():
    """Valida o autor."""

    assert SOUNDCRAFT_METADATA.author == "Audio Copilot"


def test_license():
    """Valida a licença."""

    assert SOUNDCRAFT_METADATA.license == "MIT"


def test_supported_families():
    """Valida as famílias suportadas."""

    assert SOUNDCRAFT_METADATA.supported_families == (
        "Ui",
        "Vi",
        "Si",
    )


def test_supported_models():
    """Valida os modelos suportados."""

    expected = (
        "Ui12",
        "Ui16",
        "Ui24",
        "Ui24R",
        "Vi1000",
        "Vi2000",
        "Vi3000",
        "Vi5000",
        "Vi7000",
        "Si Expression",
        "Si Performer",
        "Si Impact",
        "Si Compact",
    )

    assert SOUNDCRAFT_METADATA.supported_models == expected


def test_model_count():
    """Valida a quantidade de modelos."""

    assert len(SOUNDCRAFT_METADATA.supported_models) == 13


def test_flags():
    """Valida as flags do plugin."""

    assert SOUNDCRAFT_METADATA.official is True
    assert SOUNDCRAFT_METADATA.enabled is True


def test_metadata_is_frozen():
    """Metadata deve ser imutável."""

    try:
        SOUNDCRAFT_METADATA.version = "2.0.0"
        immutable = False
    except Exception:
        immutable = True

    assert immutable