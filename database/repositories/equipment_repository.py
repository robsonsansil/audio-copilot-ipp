"""
Audio Copilot IPP

Repositório de Equipamentos.
"""

from database.database_manager import DatabaseManager
from database.models.equipment import Equipment


class EquipmentRepository:
    """
    Repositório responsável pelo gerenciamento
    dos equipamentos.
    """

    def __init__(self):
        self.db = DatabaseManager()

    # ==================================================
    # Consultas
    # ==================================================

    def get_all(self):
        """
        Retorna todos os equipamentos cadastrados.
        """

        self.db.connect()

        rows = self.db.fetchall("""
            SELECT
                id,
                name,
                category,
                manufacturer,
                model,
                serial_number,
                asset_number,
                location,
                description,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM equipments
            ORDER BY name
        """)

        equipments = []

        for row in rows:

            equipments.append(

                Equipment(
                    id=row["id"],
                    name=row["name"],
                    category=row["category"],
                    manufacturer=row["manufacturer"],
                    model=row["model"],
                    serial_number=row["serial_number"],
                    asset_number=row["asset_number"],
                    location=row["location"],
                    description=row["description"] or "",
                    notes=row["notes"] or "",
                    favorite=bool(row["favorite"]),
                    tags=row["tags"] or "",
                    active=bool(row["active"]),
                    created_at=row["created_at"] or "",
                    updated_at=row["updated_at"] or "",
                )

            )

        self.db.disconnect()

        return equipments

    # ==================================================
    # Inserção
    # ==================================================

    def add(self, equipment: Equipment):
        """
        Adiciona um novo equipamento.
        """

        self.db.connect()

        cursor = self.db.execute("""
            INSERT INTO equipments (
                name,
                category,
                manufacturer,
                model,
                serial_number,
                asset_number,
                location,
                description,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            equipment.name,
            equipment.category,
            equipment.manufacturer,
            equipment.model,
            equipment.serial_number,
            equipment.asset_number,
            equipment.location,
            equipment.description,
            equipment.notes,
            int(equipment.favorite),
            equipment.tags,
            int(equipment.active),
            equipment.created_at,
            equipment.updated_at,
        ))

        equipment.id = cursor.lastrowid

        self.db.disconnect()

        return equipment

    # ==================================================
    # Atualização
    # ==================================================

    def update(self, equipment: Equipment):
        """
        Atualiza um equipamento existente.
        """

        equipment.touch()

        self.db.connect()

        self.db.execute("""
            UPDATE equipments
            SET
                name = ?,
                category = ?,
                manufacturer = ?,
                model = ?,
                serial_number = ?,
                asset_number = ?,
                location = ?,
                description = ?,
                notes = ?,
                favorite = ?,
                tags = ?,
                active = ?,
                updated_at = ?
            WHERE id = ?
        """, (
            equipment.name,
            equipment.category,
            equipment.manufacturer,
            equipment.model,
            equipment.serial_number,
            equipment.asset_number,
            equipment.location,
            equipment.description,
            equipment.notes,
            int(equipment.favorite),
            equipment.tags,
            int(equipment.active),
            equipment.updated_at,
            equipment.id,
        ))

        self.db.disconnect()

        return equipment

    # ==================================================
    # Exclusão
    # ==================================================

    def delete(self, equipment_id: int):
        """
        Remove um equipamento.
        """

        self.db.connect()

        self.db.execute("""
            DELETE FROM equipments
            WHERE id = ?
        """, (
            equipment_id,
        ))

        self.db.disconnect()

    # ==================================================
    # Favoritos
    # ==================================================

    def toggle_favorite(self, equipment: Equipment):
        """
        Alterna o estado de favorito.
        """

        equipment.toggle_favorite()

        self.update(equipment)

    # ==================================================
    # Ativo
    # ==================================================

    def toggle_active(self, equipment: Equipment):
        """
        Alterna o estado ativo.
        """

        equipment.toggle_active()

        self.update(equipment)

    # ==================================================
    # Utilidades
    # ==================================================

    def duplicate(self, equipment: Equipment):
        """
        Duplica um equipamento.
        """

        new_equipment = equipment.copy()

        return self.add(new_equipment)