"""

Coleção canônica de capabilities suportadas por um Official Driver Plugin.

"""



from __future__ import annotations



from dataclasses import dataclass, field



from .official_capability import OfficialCapability





@dataclass(frozen=True, slots=True)

class OfficialCapabilities:

    """

    Coleção imutável de capabilities.



    Esta classe centraliza todas as capabilities suportadas por um

    Official Driver Plugin e fornece métodos utilitários para consulta.

    """



    items: tuple[OfficialCapability, ...] = field(default_factory=tuple)



    def __iter__(self):

        """Permite iterar sobre as capabilities."""

        return iter(self.items)



    def __len__(self) -> int:

        """Quantidade de capabilities."""

        return len(self.items)



    def __bool__(self) -> bool:

        """

        Retorna True quando existe ao menos uma capability suportada.

        """

        return any(capability.supported for capability in self.items)



    def has(self, name: str) -> bool:

        """

        Verifica se uma capability é suportada.



        A busca considera aliases definidos em OfficialCapability.

        """

        for capability in self.items:

            if capability.matches(name):

                return capability.supported

        return False



    def get(self, name: str) -> OfficialCapability | None:

        """

        Retorna a capability correspondente ao nome informado.



        Retorna None caso não exista.

        """

        for capability in self.items:

            if capability.matches(name):

                return capability

        return None



    def names(self) -> tuple[str, ...]:

        """Retorna os nomes canônicos das capabilities."""

        return tuple(capability.name for capability in self.items)



    def supported(self) -> tuple[OfficialCapability, ...]:

        """Retorna apenas as capabilities suportadas."""

        return tuple(

            capability

            for capability in self.items

            if capability.supported

        )



    def unsupported(self) -> tuple[OfficialCapability, ...]:

        """Retorna apenas as capabilities não suportadas."""

        return tuple(

            capability

            for capability in self.items

            if not capability.supported

        )



    def as_dict(self) -> dict[str, bool]:

        """

        Retorna um dicionário no formato:



            {

                "dca": True,

                "scenes": False,

                ...

            }

        """

        return {

            capability.name: capability.supported

            for capability in self.items

        }



    def __contains__(self, name: object) -> bool:

        """Permite utilizar o operador 'in'."""

        if not isinstance(name, str):

            return False

        return self.get(name) is not None



    def __repr__(self) -> str:

        names = ", ".join(

            capability.name

            for capability in self.items

        )

        return (

            f"{self.__class__.__name__}("

            f"items=[{names}])"

        )




