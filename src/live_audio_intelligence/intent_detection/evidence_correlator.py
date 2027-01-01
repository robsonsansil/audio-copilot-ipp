"""
Audio Copilot

I-105.3 — Intent Detection
Component: Evidence Correlator

Responsável por correlacionar evidências produzidas pelo
Audio Analysis.

Este componente não interpreta intenções.

Este componente não calcula probabilidades.

Este componente não toma decisões.

Sua única responsabilidade é agrupar evidências
relacionadas para que os detectores de intenção possam
trabalhar sobre conjuntos consistentes de informações.

Utiliza exclusivamente os modelos oficiais do I-105.1.
"""

from __future__ import annotations

from collections import defaultdict

from live_audio_intelligence.models.evidence import Evidence


class EvidenceCorrelator:
    """
    Correlaciona evidências pertencentes ao mesmo canal.

    Nesta primeira implementação, a correlação é realizada
    exclusivamente pelo canal de origem, preservando a
    simplicidade da arquitetura.

    Futuras versões poderão utilizar janelas temporais,
    tipos de evidência e outras heurísticas, sem alterar
    a interface pública deste componente.
    """

    def correlate(
        self,
        evidences: list[Evidence],
    ) -> dict[int, list[Evidence]]:
        """
        Agrupa as evidências por canal.

        Parameters
        ----------
        evidences:
            Lista de objetos Evidence.

        Returns
        -------
        dict[int, list[Evidence]]
            Dicionário contendo todas as evidências
            agrupadas pelo canal.
        """

        groups: dict[int, list[Evidence]] = defaultdict(list)

        for evidence in evidences:
            groups[evidence.channel].append(evidence)

        return dict(groups)

    def __repr__(self) -> str:
        return "EvidenceCorrelator()"

