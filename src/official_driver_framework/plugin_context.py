"""
Contexto compartilhado dos Official Driver Plugins.

O PluginContext concentra dependências comuns utilizadas pelos plugins
oficiais, como logger, configurações e serviços compartilhados.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

from .constants import DEFAULT_LOGGER_NAME


@dataclass(frozen=True, slots=True)
class PluginContext:
    """
    Contexto compartilhado entre os Official Driver Plugins.

    Attributes
    ----------
    logger:
        Logger utilizado pelo plugin.

    configuration:
        Configurações compartilhadas.

    services:
        Serviços compartilhados (Dependency Injection).
    """

    logger: logging.Logger | None = None
    configuration: dict[str, Any] = field(default_factory=dict)
    services: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def default(cls) -> "PluginContext":
        """
        Cria um contexto padrão do framework.
        """
        return cls(
            logger=logging.getLogger(DEFAULT_LOGGER_NAME),
        )

    def get_service(self, name: str, default: Any = None) -> Any:
        """
        Recupera um serviço registrado.
        """
        return self.services.get(name, default)

    def has_service(self, name: str) -> bool:
        """
        Verifica se um serviço está registrado.
        """
        return name in self.services

    def get_config(self, key: str, default: Any = None) -> Any:
        """
        Recupera uma configuração.
        """
        return self.configuration.get(key, default)

    def has_config(self, key: str) -> bool:
        """
        Verifica se uma configuração existe.
        """
        return key in self.configuration

    def with_logger(
        self,
        logger: logging.Logger | None,
    ) -> "PluginContext":
        """
        Retorna uma nova instância com outro logger.
        """
        return PluginContext(
            logger=logger,
            configuration=dict(self.configuration),
            services=dict(self.services),
        )

    def with_configuration(
        self,
        configuration: dict[str, Any],
    ) -> "PluginContext":
        """
        Retorna uma nova instância com outra configuração.
        """
        return PluginContext(
            logger=self.logger,
            configuration=dict(configuration),
            services=dict(self.services),
        )

    def with_services(
        self,
        services: dict[str, Any],
    ) -> "PluginContext":
        """
        Retorna uma nova instância com outros serviços.
        """
        return PluginContext(
            logger=self.logger,
            configuration=dict(self.configuration),
            services=dict(services),
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"logger={self.logger!r}, "
            f"configuration={len(self.configuration)} itens, "
            f"services={len(self.services)} serviços)"
        )


