"""
Audio Copilot IPP

Gerenciador do banco de dados SQLite.
"""

import sqlite3
from pathlib import Path

from database.schema import create_tables
from database.seed import seed_database


class DatabaseManager:
    """Gerencia a conexão com o banco de dados."""

    DATABASE_NAME = "audio_copilot.db"

    def __init__(self):
        self.connection = None
        self.connected = False

    @property
    def database_path(self):
        """
        Retorna o caminho completo do banco de dados.
        """
        root = Path(__file__).resolve().parent.parent
        return root / self.DATABASE_NAME

    def connect(self):
        """
        Abre a conexão com o banco de dados.
        """

        if self.connected:
            return

        self.connection = sqlite3.connect(self.database_path)
        self.connection.row_factory = sqlite3.Row

        self.connected = True

        # Cria as tabelas
        create_tables(self.connection)

        # Popula o banco (apenas na primeira execução)
        seed_database(self.connection)

    def disconnect(self):
        """
        Fecha a conexão com o banco de dados.
        """

        if self.connection is not None:
            self.connection.close()
            self.connection = None

        self.connected = False

    # ==================================================
    # Métodos genéricos
    # ==================================================

    def execute(self, sql: str, parameters: tuple = ()):
        """
        Executa INSERT, UPDATE e DELETE.
        """

        cursor = self.connection.cursor()
        cursor.execute(sql, parameters)

        self.connection.commit()

        return cursor

    def fetchall(self, sql: str, parameters: tuple = ()):
        """
        Retorna todos os registros da consulta.
        """

        cursor = self.connection.cursor()
        cursor.execute(sql, parameters)

        return cursor.fetchall()

    def fetchone(self, sql: str, parameters: tuple = ()):
        """
        Retorna apenas um registro.
        """

        cursor = self.connection.cursor()
        cursor.execute(sql, parameters)

        return cursor.fetchone()