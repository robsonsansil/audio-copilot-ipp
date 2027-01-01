"""
I-105.7 — Final Integration

module_registry.py

Registro oficial dos módulos do Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .exceptions import (
    ModuleAlreadyRegisteredError,
    ModuleNotRegisteredError,
)


@dataclass(slots=True)
class RegisteredModule:
    """
    Representa um módulo registrado na integração.
    """

    name: str
    instance: Any
    enabled: bool = True


class ModuleRegistry:
    """
    Registro central de módulos da integração.

    Responsável apenas por registrar, localizar,
    habilitar e remover módulos.

    Não executa validações nem integrações.
    """

    def __init__(self) -> None:
        self._modules: dict[str, RegisteredModule] = {}

    @property
    def total_modules(self) -> int:
        """
        Retorna a quantidade de módulos registrados.
        """
        return len(self._modules)

    @property
    def modules(self) -> tuple[RegisteredModule, ...]:
        """
        Retorna todos os módulos registrados.
        """
        return tuple(self._modules.values())

    def register(
        self,
        name: str,
        instance: Any,
    ) -> None:
        """
        Registra um novo módulo.
        """

        if name in self._modules:
            raise ModuleAlreadyRegisteredError(
                f"Módulo '{name}' já está registrado."
            )

        self._modules[name] = RegisteredModule(
            name=name,
            instance=instance,
        )

    def unregister(
        self,
        name: str,
    ) -> None:
        """
        Remove um módulo.
        """

        if name not in self._modules:
            raise ModuleNotRegisteredError(
                f"Módulo '{name}' não está registrado."
            )

        del self._modules[name]

    def get(
        self,
        name: str,
    ) -> RegisteredModule:
        """
        Retorna um módulo registrado.
        """

        if name not in self._modules:
            raise ModuleNotRegisteredError(
                f"Módulo '{name}' não está registrado."
            )

        return self._modules[name]

    def exists(
        self,
        name: str,
    ) -> bool:
        """
        Verifica se um módulo está registrado.
        """

        return name in self._modules

    def enable(
        self,
        name: str,
    ) -> None:
        """
        Habilita um módulo.
        """

        module = self.get(name)
        module.enabled = True

    def disable(
        self,
        name: str,
    ) -> None:
        """
        Desabilita um módulo.
        """

        module = self.get(name)
        module.enabled = False

    def is_enabled(
        self,
        name: str,
    ) -> bool:
        """
        Verifica se um módulo está habilitado.
        """

        return self.get(name).enabled

    def clear(self) -> None:
        """
        Remove todos os módulos registrados.
        """

        self._modules.clear()

    def list_names(self) -> tuple[str, ...]:
        """
        Retorna apenas os nomes dos módulos.
        """

        return tuple(self._modules.keys())

    def enabled_modules(self) -> tuple[RegisteredModule, ...]:
        """
        Retorna somente módulos habilitados.
        """

        return tuple(
            module
            for module in self._modules.values()
            if module.enabled
        )

    def disabled_modules(self) -> tuple[RegisteredModule, ...]:
        """
        Retorna somente módulos desabilitados.
        """

        return tuple(
            module
            for module in self._modules.values()
            if not module.enabled
        )

