"""
Audio Copilot

I-105.3 — Intent Detection
Component: False Positive Filter

Responsável por reduzir falsos positivos antes que as
evidências sejam interpretadas pelos detectores de intenção.

Este componente não interpreta intenções.

Este componente não calcula probabilidades.

Este componente não produz objetos Intent.

Este componente não toma decisões.

Sua única responsabilidade é remover evidências com baixa
confiabilidade, preservando apenas aquelas consideradas
aptas para o processo de identificação de intenções.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from live_audio_intelligence.models.evidence import Evidence


class FalsePositiveFilter:
    """
    Filtra evidências de baixa confiança.

    Nesta primeira implementação, o filtro considera apenas
    o atributo 'confidence' da Evidence.

    Futuras versões poderão utilizar critérios adicionais,
    como recorrência, janela temporal e consistência entre
    analisadores, sem alterar a interface pública.
    """

    DEFAULT_THRESHOLD = 0.50

    def filter(
        self,
        evidences: list[Evidence],
        threshold: float = DEFAULT_THRESHOLD,
    ) -> list[Evidence]:
        """
        Remove evidências cuja confiança seja inferior ao
        limite especificado.

        Parameters
        ----------
        evidences:
            Lista de objetos Evidence.

        threshold:
            Valor mínimo aceito para confidence.

        Returns
        -------
        list[Evidence]
            Lista contendo apenas as evidências válidas.
        """

        return [
            evidence
            for evidence in evidences
            if evidence.confidence >= threshold
        ]

    def __repr__(self) -> str:
        return (
            "FalsePositiveFilter("
            f"threshold={self.DEFAULT_THRESHOLD:.2f})"
        )

