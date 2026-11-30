"""
Audio Copilot IPP

Modelo base para todas as entidades do sistema.
"""

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime


@dataclass
class BaseModel:
    """
    Classe base para as entidades do sistema.
    """

    name: str = ""

    description: str = ""

    favorite: bool = False

    tags: str = ""

    active: bool = True

    created_at: str = ""

    updated_at: str = ""

    # ==================================================
    # Inicialização
    # ==================================================

    def __post_init__(self):
        """
        Inicializa automaticamente as datas.
        """

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        if not self.created_at:
            self.created_at = now

        if not self.updated_at:
            self.updated_at = now

    # ==================================================
    # Conversões
    # ==================================================

    def to_dict(self):
        """
        Converte a entidade para dicionário.
        """

        return self.__dict__.copy()

    # --------------------------------------------------

    @classmethod
    def from_dict(
        cls,
        data,
    ):
        """
        Cria a entidade a partir de um dicionário.
        """

        return cls(**data)

    # ==================================================
    # Interface
    # ==================================================

    def to_row(self):
        """
        Deve ser implementado pelas subclasses.
        """

        raise NotImplementedError

    # --------------------------------------------------

    def searchable_text(self):
        """
        Texto utilizado pela pesquisa.

        Concatena automaticamente todos os
        valores exibidos na tabela.
        """

        values = []

        for value in self.to_row():

            if value is None:
                continue

            values.append(str(value))

        values.append(self.description)

        values.append(self.tags)

        return " ".join(values)

    # --------------------------------------------------

    @property
    def display_name(self):
        """
        Nome amigável da entidade.
        """

        return self.name

    # ==================================================
    # Tags
    # ==================================================

    @property
    def tags_list(self):
        """
        Retorna as tags como lista.
        """

        return [

            tag.strip()

            for tag in self.tags.split(",")

            if tag.strip()

        ]

    # --------------------------------------------------

    def has_tag(
        self,
        tag,
    ):
        """
        Verifica se possui uma tag.
        """

        return tag.lower() in [

            t.lower()

            for t in self.tags_list

        ]

    # --------------------------------------------------

    def add_tag(
        self,
        tag,
    ):
        """
        Adiciona uma nova tag.
        """

        if self.has_tag(tag):
            return

        tags = self.tags_list

        tags.append(tag)

        self.tags = ", ".join(sorted(tags))

    # --------------------------------------------------

    def remove_tag(
        self,
        tag,
    ):
        """
        Remove uma tag.
        """

        self.tags = ", ".join(

            t

            for t in self.tags_list

            if t.lower() != tag.lower()

        )

    # ==================================================
    # Estado
    # ==================================================

    def toggle_active(self):
        """
        Alterna o estado ativo.
        """

        self.active = not self.active

        self.touch()

    # --------------------------------------------------

    def toggle_favorite(self):
        """
        Alterna favorito.
        """

        self.favorite = not self.favorite

        self.touch()

    # --------------------------------------------------

    @property
    def is_active(self):
        """
        Retorna se o registro está ativo.
        """

        return self.active

    # --------------------------------------------------

    @property
    def is_favorite(self):
        """
        Retorna se é favorito.
        """

        return self.favorite

    # ==================================================
    # Datas
    # ==================================================

    def touch(self):
        """
        Atualiza a data da última alteração.
        """

        self.updated_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    # ==================================================
    # Cópia
    # ==================================================

    def copy(self):
        """
        Cria uma cópia da entidade.
        """

        entity = deepcopy(self)

        if hasattr(entity, "id"):
            entity.id = None

        entity.touch()

        return entity

    # ==================================================
    # Representação
    # ==================================================

    def __str__(self):
        return self.display_name

    # --------------------------------------------------

    def __repr__(self):

        entity_id = getattr(
            self,
            "id",
            None,
        )

        return (
            f"{self.__class__.__name__}("
            f"id={entity_id}, "
            f"name='{self.display_name}'"
            f")"
        )