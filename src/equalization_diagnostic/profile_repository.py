"""
Audio Copilot 

Repositório dos perfis
recomendados de
equalização.
"""

from equalization_diagnostic.profile import (
    EqualizationProfile,
)


class ProfileRepository:
    """
    Responsável por fornecer os
    perfis recomendados de
    equalização.
    """

    def get_profile(
        self,
        profile: EqualizationProfile,
    ) -> dict:
        """
        Retorna a configuração
        recomendada para o
        perfil informado.
        """

        profiles = {
            EqualizationProfile.VOCAL: {},
            EqualizationProfile.SPEECH: {},
            EqualizationProfile.ACOUSTIC_GUITAR: {},
            EqualizationProfile.ELECTRIC_GUITAR: {},
            EqualizationProfile.BASS: {},
            EqualizationProfile.KEYBOARD: {},
            EqualizationProfile.CAJON: {},
        }

        return profiles.get(
            profile,
            {},
        )

