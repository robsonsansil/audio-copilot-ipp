"""
Audio Copilot IPP

Modelo de Canal.
"""

from copy import deepcopy


class Channel:
    """
    Representa um canal de áudio do sistema.
    """

    def __init__(
        self,
        id=None,
        number=1,
        name="",
        color="red",
        group_name="",
        input_type="XLR",
        profile_id=None,
        equipment_id=None,
    ):
        self.id = id

        self.number = number

        self.name = name

        self.color = color

        self.group_name = group_name

        self.input_type = input_type

        self.profile_id = profile_id

        self.equipment_id = equipment_id

    # ==================================================
    # Conversões
    # ==================================================

    def to_dict(self):
        """
        Converte o objeto para um dicionário.
        """

        return {
            "id": self.id,
            "number": self.number,
            "name": self.name,
            "color": self.color,
            "group_name": self.group_name,
            "input_type": self.input_type,
            "profile_id": self.profile_id,
            "equipment_id": self.equipment_id,
        }

    # --------------------------------------------------

    @classmethod
    def from_dict(cls, data):
        """
        Cria um objeto a partir de um dicionário.
        """

        return cls(
            id=data.get("id"),
            number=data.get("number", 1),
            name=data.get("name", ""),
            color=data.get("color", "red"),
            group_name=data.get("group_name", ""),
            input_type=data.get(
                "input_type",
                "XLR",
            ),
            profile_id=data.get("profile_id"),
            equipment_id=data.get("equipment_id"),
        )

    # ==================================================
    # Interface
    # ==================================================

    def to_row(self):
        """
        Retorna os dados para exibição na tabela.
        """

        return [
            self.number,
            self.name,
            self.color,
            self.group_name,
            self.input_type,
            self.profile_id or "",
            self.equipment_id or "",
        ]

    # --------------------------------------------------

    def searchable_text(self):
        """
        Retorna o texto utilizado pela pesquisa.
        """

        return " ".join([
            str(self.number),
            self.name,
            self.color,
            self.group_name,
            self.input_type,
            str(self.profile_id or ""),
            str(self.equipment_id or ""),
        ])

    # ==================================================
    # Utilidades
    # ==================================================

    def copy(self):
        """
        Cria uma cópia do canal.
        """

        channel = deepcopy(self)

        channel.id = None

        return channel

    # --------------------------------------------------

    def __repr__(self):
        """
        Representação textual do objeto.
        """

        return (
            "Channel("
            f"id={self.id}, "
            f"number={self.number}, "
            f"name='{self.name}', "
            f"group_name='{self.group_name}', "
            f"input_type='{self.input_type}'"
            ")"
        )