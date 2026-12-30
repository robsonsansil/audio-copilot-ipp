"""
Audio Copilot

Official Driver Framework

Plugin Loader.
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil

import src.official_drivers

from official_driver_framework.official_driver_plugin import (
    OfficialDriverPlugin,
)


class PluginLoader:
    """
    Localiza, importa e instancia todos os
    Plugins Oficiais disponíveis.

    O PluginLoader possui apenas uma
    responsabilidade: descobrir os plugins
    existentes e criar suas respectivas
    instâncias.

    Nenhuma validação é realizada nesta
    etapa.
    """

    def load_plugins(
        self,
    ) -> list[OfficialDriverPlugin]:
        """
        Carrega todos os Plugins Oficiais.

        Returns
        -------
        list[OfficialDriverPlugin]
            Lista contendo todas as
            instâncias encontradas.
        """
        plugins: list[OfficialDriverPlugin] = []

        package = src.official_drivers

        for manufacturer in pkgutil.iter_modules(
            package.__path__,
        ):
            module_name = (
                f"{package.__name__}."
                f"{manufacturer.name}."
                "plugin_contract"
            )

            try:
                module = importlib.import_module(
                    module_name,
                )
            except ModuleNotFoundError:
                continue

            for _, cls in inspect.getmembers(
                module,
                inspect.isclass,
            ):
                if cls.__module__ != module.__name__:
                    continue

                if cls is OfficialDriverPlugin:
                    continue

                if not issubclass(
                    cls,
                    OfficialDriverPlugin,
                ):
                    continue

                plugins.append(cls())

        plugins.sort(
            key=lambda plugin: plugin.plugin_id,
        )

        return plugins


__all__ = [
    "PluginLoader",
]
