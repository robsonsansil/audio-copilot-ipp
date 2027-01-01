"""
Testes para ProfileRepository.
"""

from equalization_diagnostic.profile import (
    EqualizationProfile,
)
from equalization_diagnostic.profile_repository import (
    ProfileRepository,
)


def test_repository_creation():
    """
    Deve criar o ProfileRepository.
    """

    repository = ProfileRepository()

    assert repository is not None


def test_get_vocal_profile():
    """
    Deve retornar o perfil Vocal.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.VOCAL
    )

    assert profile == {}


def test_get_speech_profile():
    """
    Deve retornar o perfil Speech.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.SPEECH
    )

    assert profile == {}


def test_get_acoustic_guitar_profile():
    """
    Deve retornar o perfil Violão.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.ACOUSTIC_GUITAR
    )

    assert profile == {}


def test_get_electric_guitar_profile():
    """
    Deve retornar o perfil Guitarra.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.ELECTRIC_GUITAR
    )

    assert profile == {}


def test_get_bass_profile():
    """
    Deve retornar o perfil Baixo.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.BASS
    )

    assert profile == {}


def test_get_keyboard_profile():
    """
    Deve retornar o perfil Teclado.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.KEYBOARD
    )

    assert profile == {}


def test_get_cajon_profile():
    """
    Deve retornar o perfil Cajón.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        EqualizationProfile.CAJON
    )

    assert profile == {}


def test_invalid_profile_returns_empty_dict():
    """
    Deve retornar um dicionário vazio
    para um perfil inexistente.
    """

    repository = ProfileRepository()

    profile = repository.get_profile(
        None
    )

    assert profile == {}


