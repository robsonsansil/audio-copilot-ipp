"""

Modelo canônico de uma capability suportada por um Official Driver Plugin.

"""



from __future__ import annotations



from dataclasses import dataclass, field





@dataclass(frozen=True, slots=True)

class OfficialCapability:

    """

    Representa uma única capability suportada (ou não) por um driver oficial.



    Attributes

    ----------

    _name:

        Nome canônico da capability.



    _supported:

        Indica se a capability é suportada.



    aliases:

        Nomes alternativos aceitos para compatibilidade retroativa.

    """



    _name: str

    _supported: bool = False

    aliases: tuple[str, ...] = field(default_factory=tuple)



    @property

    def name(self) -> str:

        """Nome canônico da capability."""

        return self._name



    @property

    def supported(self) -> bool:

        """Indica se a capability é suportada."""

        return self._supported



    def matches(self, name: str) -> bool:

        """

        Verifica se um nome corresponde à capability.



        A comparação é case-insensitive e considera aliases.

        """

        normalized = name.strip().casefold()



        if normalized == self._name.casefold():

            return True



        return any(

            normalized == alias.casefold()

            for alias in self.aliases

        )



    def as_dict(self) -> dict[str, object]:

        """Retorna uma representação serializável."""

        return {

            "name": self._name,

            "supported": self._supported,

            "aliases": self.aliases,

        }



    def __bool__(self) -> bool:

        """Permite utilizar a capability diretamente em expressões booleanas."""

        return self._supported



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"name={self._name!r}, "

            f"supported={self._supported!r})"

        )




