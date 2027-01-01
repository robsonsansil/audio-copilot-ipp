"""
I-105.7 — Final Integration

pipeline_validator.py

Validador oficial dos pipelines do Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .exceptions import (
    ModuleNotRegisteredError,
    PipelineValidationError,
)


@dataclass(slots=True, frozen=True)
class Pipeline:
    """
    Representa um pipeline oficial.
    """

    name: str

    stages: tuple[str, ...]


class PipelineValidator:
    """
    Responsável por validar os pipelines oficiais do
    Live Audio Intelligence.
    """

    OFFICIAL_PIPELINE: tuple[str, ...] = (
        "continuous_monitoring",
        "audio_analysis",
        "intent_detection",
        "context_engine",
        "ai_supervisor",
        "knowledge_engine",
        "decision_engine",
        "safety_engine",
        "action_engine",
        "recovery_engine",
    )

    def __init__(self) -> None:
        self._pipelines: dict[str, Pipeline] = {}

    @property
    def pipelines(self) -> tuple[Pipeline, ...]:
        """
        Retorna os pipelines registrados.
        """
        return tuple(self._pipelines.values())

    @property
    def total_pipelines(self) -> int:
        """
        Quantidade de pipelines registrados.
        """
        return len(self._pipelines)

    def register(self, pipeline: Pipeline) -> None:
        """
        Registra um pipeline.
        """

        self._pipelines[pipeline.name] = pipeline

    def unregister(self, name: str) -> None:
        """
        Remove um pipeline registrado.
        """

        if name not in self._pipelines:
            raise ModuleNotRegisteredError(
                f"Pipeline '{name}' não está registrado."
            )

        del self._pipelines[name]

    def exists(self, name: str) -> bool:
        """
        Verifica se um pipeline está registrado.
        """

        return name in self._pipelines

    def get(self, name: str) -> Pipeline:
        """
        Obtém um pipeline.
        """

        try:
            return self._pipelines[name]
        except KeyError as exc:
            raise ModuleNotRegisteredError(
                f"Pipeline '{name}' não encontrado."
            ) from exc

    def clear(self) -> None:
        """
        Remove todos os pipelines.
        """

        self._pipelines.clear()

    def validate(self) -> bool:
        """
        Valida todos os pipelines registrados.
        """

        if not self._pipelines:
            raise PipelineValidationError(
                "Nenhum pipeline registrado."
            )

        for pipeline in self._pipelines.values():

            if not pipeline.stages:
                raise PipelineValidationError(
                    f"Pipeline '{pipeline.name}' vazio."
                )

            for stage in pipeline.stages:

                if not isinstance(stage, str):
                    raise PipelineValidationError(
                        f"Etapa inválida no pipeline "
                        f"'{pipeline.name}'."
                    )

                if not stage.strip():
                    raise PipelineValidationError(
                        f"Etapa vazia no pipeline "
                        f"'{pipeline.name}'."
                    )

        return True

