"""
Audio Copilot IPP

Repository de Eventos.
"""

from database.database_manager import DatabaseManager
from database.models.event import Event


class EventRepository:
    """
    Responsável pelo acesso aos dados de Eventos.
    """

    def __init__(self):
        self.db = DatabaseManager()
        self.db.connect()

    # ==================================================
    # Consultas
    # ==================================================

    def get_all(self):
        """
        Retorna todos os eventos cadastrados.
        """

        rows = self.db.fetchall("""
            SELECT
                id,
                project_id,
                name,
                description,
                event_date,
                event_time,
                location,
                operator,
                status,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM events
            ORDER BY
                event_date DESC,
                event_time DESC,
                name
        """)

        return [
            Event.from_dict(dict(row))
            for row in rows
        ]

    # --------------------------------------------------

    def get_by_id(self, event_id):
        """
        Retorna um evento pelo ID.
        """

        row = self.db.fetchone("""
            SELECT
                id,
                project_id,
                name,
                description,
                event_date,
                event_time,
                location,
                operator,
                status,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM events
            WHERE id = ?
        """, (event_id,))

        if row is None:
            return None

        return Event.from_dict(dict(row))

    # ==================================================
    # Compatibilidade
    # ==================================================

    def add(self, event):
        """
        Alias para insert().

        Mantém compatibilidade com o CrudPage.
        """

        return self.insert(event)

    # ==================================================
    # Persistência
    # ==================================================

    def insert(self, event):
        """
        Insere um novo evento.
        """

        cursor = self.db.execute("""
            INSERT INTO events (
                project_id,
                name,
                description,
                event_date,
                event_time,
                location,
                operator,
                status,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event.project_id,
            event.name,
            event.description,
            event.event_date,
            event.event_time,
            event.location,
            event.operator,
            event.status,
            event.notes,
            int(event.favorite),
            event.tags,
            int(event.active),
            event.created_at,
            event.updated_at,
        ))

        event.id = cursor.lastrowid

        return event

    # --------------------------------------------------

    def update(self, event):
        """
        Atualiza um evento existente.
        """

        event.touch()

        self.db.execute("""
            UPDATE events
            SET
                project_id = ?,
                name = ?,
                description = ?,
                event_date = ?,
                event_time = ?,
                location = ?,
                operator = ?,
                status = ?,
                notes = ?,
                favorite = ?,
                tags = ?,
                active = ?,
                updated_at = ?
            WHERE id = ?
        """, (
            event.project_id,
            event.name,
            event.description,
            event.event_date,
            event.event_time,
            event.location,
            event.operator,
            event.status,
            event.notes,
            int(event.favorite),
            event.tags,
            int(event.active),
            event.updated_at,
            event.id,
        ))

        return event

    # --------------------------------------------------

    def delete(self, event_id):
        """
        Remove um evento.
        """

        self.db.execute("""
            DELETE FROM events
            WHERE id = ?
        """, (event_id,))

    # ==================================================
    # Favoritos
    # ==================================================

    def toggle_favorite(self, event):
        """
        Alterna o estado de favorito.
        """

        event.toggle_favorite()

        self.update(event)

    # --------------------------------------------------

    def toggle_active(self, event):
        """
        Alterna o estado ativo.
        """

        event.toggle_active()

        self.update(event)

    # ==================================================
    # Utilidades
    # ==================================================

    def duplicate(self, event):
        """
        Duplica um evento.
        """

        new_event = event.copy()

        return self.insert(new_event)