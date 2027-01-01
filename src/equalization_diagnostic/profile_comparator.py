"""
Audio Copilot 

Responsável por comparar um canal
com um perfil recomendado de
equalização.
"""

from equalization_diagnostic.profile import (
    EqualizationProfile,
)
from equalization_diagnostic.profile_repository import (
    ProfileRepository,
)


class ProfileComparator:
    """
    Compara um canal com um perfil
    recomendado.
    """

    def __init__(self):
        """
        Inicializa o comparador.
        """

        self._repository = (
            ProfileRepository()
        )

    @property
    def repository(
        self,
    ) -> ProfileRepository:
        """
        Retorna o repositório
        de perfis.
        """

        return self._repository

    def compare(
        self,
        channel,
        profile: EqualizationProfile,
    ) -> dict:
        """
        Compara um canal com um
        perfil recomendado.

        Nesta primeira etapa apenas
        retorna o perfil carregado.
        """

        if profile is None:
            return {}

        return self.repository.get_profile(
            profile,
        )

