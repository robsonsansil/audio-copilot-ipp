"""
Audio Copilot IPP

Repositório de Canais.
"""

from database.database_manager import DatabaseManager
from database.models.channel import Channel


class ChannelRepository:
    """
    Repositório responsável pelo gerenciamento
    dos canais de áudio.
    """

    def __init__(self):
        self.db = DatabaseManager()

    # ==================================================
    # Consultas
    # ==================================================

    def get_all(self):
        """
        Retorna todos os canais cadastrados.
        """

        self.db.connect()

        rows = self.db.fetchall("""
            SELECT
                id,
                number,
                name,
                color,
                group_name,
                input_type,
                profile_id,
                equipment_id
            FROM channels
            ORDER BY number
        """)

        channels = []

        for row in rows:

            channels.append(

                Channel(
                    id=row["id"],
                    number=row["number"],
                    name=row["name"],
                    color=row["color"],
                    group_name=row["group_name"],
                    input_type=row["input_type"],
                    profile_id=row["profile_id"],
                    equipment_id=row["equipment_id"],
                )

            )

        self.db.disconnect()

        return channels

    # ==================================================
    # Inserção
    # ==================================================

    def add(self, channel: Channel):
        """
        Adiciona um novo canal.
        """

        self.db.connect()

        cursor = self.db.execute("""
            INSERT INTO channels (
                number,
                name,
                color,
                group_name,
                input_type,
                profile_id,
                equipment_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            channel.number,
            channel.name,
            channel.color,
            channel.group_name,
            channel.input_type,
            channel.profile_id,
            channel.equipment_id,
        ))

        channel.id = cursor.lastrowid

        self.db.disconnect()

        return channel

    # ==================================================
    # Atualização
    # ==================================================

    def update(self, channel: Channel):
        """
        Atualiza um canal existente.
        """

        self.db.connect()

        self.db.execute("""
            UPDATE channels
            SET
                number = ?,
                name = ?,
                color = ?,
                group_name = ?,
                input_type = ?,
                profile_id = ?,
                equipment_id = ?
            WHERE id = ?
        """, (
            channel.number,
            channel.name,
            channel.color,
            channel.group_name,
            channel.input_type,
            channel.profile_id,
            channel.equipment_id,
            channel.id,
        ))

        self.db.disconnect()

        return channel

    # ==================================================
    # Exclusão
    # ==================================================

    def delete(self, channel_id: int):
        """
        Remove um canal.
        """

        self.db.connect()

        self.db.execute("""
            DELETE FROM channels
            WHERE id = ?
        """, (
            channel_id,
        ))

        self.db.disconnect()