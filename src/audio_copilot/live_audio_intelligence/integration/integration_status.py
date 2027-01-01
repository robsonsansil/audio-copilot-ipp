"""
I-105.7 — Final Integration

integration_status.py

Estado da integração final do Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class IntegrationState(str, Enum):
    """
    Estados possíveis da integração.
    """

    NOT_STARTED = "not_started"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"


@dataclass(slots=True)
class IntegrationStatus:
    """
    Representa o estado atual da integração.
    """

    state: IntegrationState = IntegrationState.NOT_STARTED

    started_at: datetime | None = None

    finished_at: datetime | None = None

    total_modules: int = 0

    validated_modules: int = 0

    failed_modules: int = 0

    messages: list[str] = field(default_factory=list)

    @property
    def is_running(self) -> bool:
        """
        Indica se a integração está em execução.
        """
        return self.state == IntegrationState.RUNNING

    @property
    def is_success(self) -> bool:
        """
        Indica se a integração foi concluída com sucesso.
        """
        return self.state == IntegrationState.SUCCESS

    @property
    def is_failed(self) -> bool:
        """
        Indica se a integração falhou.
        """
        return self.state == IntegrationState.FAILED

    @property
    def progress(self) -> float:
        """
        Retorna o percentual de progresso.
        """
        if self.total_modules == 0:
            return 0.0

        progress = (
            self.validated_modules / self.total_modules
        ) * 100

        return round(progress, 2)

    @property
    def summary(self) -> dict:
        """
        Retorna um resumo da integração.
        """
        return {
            "state": self.state.value,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "total_modules": self.total_modules,
            "validated_modules": self.validated_modules,
            "failed_modules": self.failed_modules,
            "progress": self.progress,
            "messages": list(self.messages),
        }

    def start(self) -> None:
        """
        Inicia a integração.
        """
        self.state = IntegrationState.RUNNING
        self.started_at = datetime.now()
        self.finished_at = None

    def finish_success(self) -> None:
        """
        Finaliza a integração com sucesso.
        """
        self.state = IntegrationState.SUCCESS
        self.finished_at = datetime.now()

    def finish_failure(self) -> None:
        """
        Finaliza a integração com falha.
        """
        self.state = IntegrationState.FAILED
        self.finished_at = datetime.now()

    def register_success(self) -> None:
        """
        Incrementa o contador de módulos validados.
        """
        self.validated_modules += 1

    def register_failure(self) -> None:
        """
        Incrementa o contador de falhas.
        """
        self.failed_modules += 1

    def add_message(self, message: str) -> None:
        """
        Adiciona uma mensagem ao histórico.
        """
        self.messages.append(message)

    def clear_messages(self) -> None:
        """
        Remove todas as mensagens.
        """
        self.messages.clear()

    def reset(self) -> None:
        """
        Restaura o estado inicial da integração.
        """
        self.state = IntegrationState.NOT_STARTED

        self.started_at = None
        self.finished_at = None

        self.total_modules = 0
        self.validated_modules = 0
        self.failed_modules = 0

        self.messages.clear()

