"""
Audio Copilot IPP

Repository de Projetos.
"""

from database.database_manager import DatabaseManager
from database.models.project import Project


class ProjectRepository:
    """
    Responsável pelo acesso aos dados de Projetos.
    """

    def __init__(self):
        self.db = DatabaseManager()
        self.db.connect()

    # ==================================================
    # Consultas
    # ==================================================

    def get_all(self):
        """
        Retorna todos os projetos cadastrados.
        """

        rows = self.db.fetchall("""
            SELECT
                id,
                name,
                category,
                description,
                location,
                responsible,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM projects
            ORDER BY name
        """)

        return [
            Project.from_dict(dict(row))
            for row in rows
        ]

    # --------------------------------------------------

    def get_by_id(self, project_id):
        """
        Retorna um projeto pelo ID.
        """

        row = self.db.fetchone("""
            SELECT
                id,
                name,
                category,
                description,
                location,
                responsible,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            FROM projects
            WHERE id = ?
        """, (project_id,))

        if row is None:
            return None

        return Project.from_dict(dict(row))

    # ==================================================
    # Compatibilidade
    # ==================================================

    def add(self, project):
        """
        Alias para insert().

        Mantém compatibilidade com o CrudPage.
        """

        return self.insert(project)

    # ==================================================
    # Persistência
    # ==================================================

    def insert(self, project):
        """
        Insere um novo projeto.
        """

        cursor = self.db.execute("""
            INSERT INTO projects (
                name,
                category,
                description,
                location,
                responsible,
                notes,
                favorite,
                tags,
                active,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            project.name,
            project.category,
            project.description,
            project.location,
            project.responsible,
            project.notes,
            int(project.favorite),
            project.tags,
            int(project.active),
            project.created_at,
            project.updated_at,
        ))

        project.id = cursor.lastrowid

        return project

    # --------------------------------------------------

    def update(self, project):
        """
        Atualiza um projeto existente.
        """

        project.touch()

        self.db.execute("""
            UPDATE projects
            SET
                name = ?,
                category = ?,
                description = ?,
                location = ?,
                responsible = ?,
                notes = ?,
                favorite = ?,
                tags = ?,
                active = ?,
                updated_at = ?
            WHERE id = ?
        """, (
            project.name,
            project.category,
            project.description,
            project.location,
            project.responsible,
            project.notes,
            int(project.favorite),
            project.tags,
            int(project.active),
            project.updated_at,
            project.id,
        ))

        return project

    # --------------------------------------------------

    def delete(self, project_id):
        """
        Remove um projeto.
        """

        self.db.execute("""
            DELETE FROM projects
            WHERE id = ?
        """, (project_id,))

    # ==================================================
    # Favoritos
    # ==================================================

    def toggle_favorite(self, project):
        """
        Alterna o estado de favorito.
        """

        project.toggle_favorite()

        self.update(project)

    # --------------------------------------------------

    def toggle_active(self, project):
        """
        Alterna o estado ativo.
        """

        project.toggle_active()

        self.update(project)

    # ==================================================
    # Utilidades
    # ==================================================

    def duplicate(self, project):
        """
        Duplica um projeto.
        """

        new_project = project.copy()

        return self.insert(new_project)