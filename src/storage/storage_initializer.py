"""
Audio Copilot 
Storage Initializer
"""

from __future__ import annotations

import json
import sqlite3

from utils.app_paths import AppPaths


class StorageInitializer:
    """
    Responsável por preparar o ambiente de armazenamento
    do Audio Copilot na primeira execução.
    """

    @classmethod
    def initialize(cls) -> None:
        """
        Inicializa toda a estrutura de armazenamento.
        """

        cls._create_directories()

        cls._create_config_files()

        cls._create_database()

    # ------------------------------------------------------------------
    # Diretórios
    # ------------------------------------------------------------------

    @classmethod
    def _create_directories(cls) -> None:

        for directory in AppPaths.all_directories():
            directory.mkdir(
                parents=True,
                exist_ok=True,
            )

    # ------------------------------------------------------------------
    # Arquivos de configuração
    # ------------------------------------------------------------------

    @classmethod
    def _create_config_files(cls) -> None:

        cls._create_json(
            AppPaths.APP_CONFIG,
            {
                "language": "pt-BR",
                "theme": "dark",
                "autosave": True,
                "version": "1.0.0"
            }
        )

        cls._create_json(
            AppPaths.UI_CONFIG,
            {
                "window_width": 1400,
                "window_height": 900,
                "maximized": False
            }
        )

        cls._create_json(
            AppPaths.AUDIO_CONFIG,
            {
                "sample_rate": 48000,
                "buffer_size": 256,
                "driver": ""
            }
        )

    # ------------------------------------------------------------------
    # Banco de dados
    # ------------------------------------------------------------------

    @classmethod
    def _create_database(cls) -> None:

        if AppPaths.DATABASE.exists():
            return

        connection = sqlite3.connect(AppPaths.DATABASE)

        connection.close()

    # ------------------------------------------------------------------
    # Utilitário
    # ------------------------------------------------------------------

    @staticmethod
    def _create_json(path, data) -> None:

        if path.exists():
            return

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )


