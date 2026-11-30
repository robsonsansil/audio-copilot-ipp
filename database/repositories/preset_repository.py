"""
Audio Copilot IPP

Repositório de Presets.
"""

from database.database_manager import DatabaseManager
from database.models.preset import Preset


class PresetRepository:
    """Repositório de presets."""

    def __init__(self):
        self.db = DatabaseManager()

    # ==================================================
    # Consultas
    # ==================================================

    def get_all(self):
        """
        Retorna todos os presets cadastrados.
        """

        self.db.connect()

        rows = self.db.fetchall("""
            SELECT
                id,
                name,
                category,
                preset_type,
                description,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM presets
            ORDER BY name
        """)

        presets = []

        for row in rows:

            presets.append(
                Preset(
                    id=row["id"],
                    name=row["name"],
                    category=row["category"],
                    preset_type=row["preset_type"],
                    description=row["description"] or "",
                    favorite=bool(row["favorite"]),
                    tags=row["tags"] or "",
                    active=bool(row["active"]),
                    created_at=row["created_at"] or "",
                    updated_at=row["updated_at"] or "",
                )
            )

        self.db.disconnect()

        return presets

    # ==================================================
    # Inserção
    # ==================================================

    def add(
        self,
        preset: Preset,
    ):
        """
        Adiciona um novo preset.
        """

        self.db.connect()

        cursor = self.db.execute("""
            INSERT INTO presets (

                name,

                category,

                preset_type,

                description,

                favorite,

                tags,

                active,

                created_at,

                updated_at

            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            preset.name,

            preset.category,

            preset.preset_type,

            preset.description,

            int(preset.favorite),

            preset.tags,

            int(preset.active),

            preset.created_at,

            preset.updated_at,

        ))

        preset.id = cursor.lastrowid

        self.db.disconnect()

        return preset

    # ==================================================
    # Atualização
    # ==================================================

    def update(
        self,
        preset: Preset,
    ):
        """
        Atualiza um preset existente.
        """

        preset.touch()

        self.db.connect()

        self.db.execute("""
            UPDATE presets

            SET

                name=?,

                category=?,

                preset_type=?,

                description=?,

                favorite=?,

                tags=?,

                active=?,

                updated_at=?

            WHERE id=?
        """, (

            preset.name,

            preset.category,

            preset.preset_type,

            preset.description,

            int(preset.favorite),

            preset.tags,

            int(preset.active),

            preset.updated_at,

            preset.id,

        ))

        self.db.disconnect()

        return preset

    # ==================================================
    # Exclusão
    # ==================================================

    def delete(
        self,
        preset_id: int,
    ):
        """
        Exclui um preset.
        """

        self.db.connect()

        self.db.execute("""
            DELETE FROM presets
            WHERE id=?
        """, (
            preset_id,
        ))

        self.db.disconnect()

    # ==================================================
    # Favoritos
    # ==================================================

    def toggle_favorite(
        self,
        preset: Preset,
    ):
        """
        Alterna o estado de favorito.
        """

        preset.toggle_favorite()

        self.update(preset)

    # ==================================================
    # Ativo
    # ==================================================

    def toggle_active(
        self,
        preset: Preset,
    ):
        """
        Alterna o estado ativo.
        """

        preset.toggle_active()

        self.update(preset)