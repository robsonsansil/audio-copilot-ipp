"""
Audio Copilot 
Recommendation Registry

Registro central dos perfis de recomendação.
"""

from __future__ import annotations

from recommendations.defaults import DEFAULT_PROFILES
from recommendations.profile import RecommendationProfile
from checklist.channel_type import ChannelType


class RecommendationRegistry:
    """
    Registro dos perfis de recomendação.
    """

    @classmethod
    def get(
        cls,
        channel_type: ChannelType,
    ) -> RecommendationProfile:
        """
        Retorna o perfil correspondente ao tipo do canal.
        """

        return DEFAULT_PROFILES[channel_type]

    @classmethod
    def has(
        cls,
        channel_type: ChannelType,
    ) -> bool:
        """
        Verifica se existe um perfil registrado.
        """

        return channel_type in DEFAULT_PROFILES

    @classmethod
    def all(
        cls,
    ) -> dict[ChannelType, RecommendationProfile]:
        """
        Retorna todos os perfis registrados.
        """

        return DEFAULT_PROFILES.copy()


