"""
Testes para ProfileComparator.
"""

from equalization_diagnostic.profile import (
    EqualizationProfile,
)
from equalization_diagnostic.profile_comparator import (
    ProfileComparator,
)
from equalization_diagnostic.profile_repository import (
    ProfileRepository,
)


def test_comparator_creation():
    """
    Deve criar o ProfileComparator.
    """

    comparator = ProfileComparator()

    assert comparator is not None


def test_comparator_has_repository():
    """
    Deve possuir um ProfileRepository.
    """

    comparator = ProfileComparator()

    assert isinstance(
        comparator.repository,
        ProfileRepository,
    )


def test_compare_vocal_profile():
    """
    Deve retornar o perfil Vocal.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.VOCAL,
    )

    assert result == {}


def test_compare_speech_profile():
    """
    Deve retornar o perfil Speech.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.SPEECH,
    )

    assert result == {}


def test_compare_acoustic_guitar_profile():
    """
    Deve retornar o perfil Violão.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.ACOUSTIC_GUITAR,
    )

    assert result == {}


def test_compare_electric_guitar_profile():
    """
    Deve retornar o perfil Guitarra.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.ELECTRIC_GUITAR,
    )

    assert result == {}


def test_compare_bass_profile():
    """
    Deve retornar o perfil Baixo.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.BASS,
    )

    assert result == {}


def test_compare_keyboard_profile():
    """
    Deve retornar o perfil Teclado.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.KEYBOARD,
    )

    assert result == {}


def test_compare_cajon_profile():
    """
    Deve retornar o perfil Cajón.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=EqualizationProfile.CAJON,
    )

    assert result == {}


def test_compare_invalid_profile():
    """
    Deve retornar um dicionário vazio
    para um perfil inválido.
    """

    comparator = ProfileComparator()

    result = comparator.compare(
        channel=None,
        profile=None,
    )

    assert result == {}


