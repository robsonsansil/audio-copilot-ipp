"""

Audio Copilot



Device Discovery Engine



Version information.

"""



from dataclasses import dataclass



from src.discovery.constants import (

    MODULE_NAME,

    MODULE_VERSION,

)





@dataclass(frozen=True, slots=True)

class Version:

    """

    Representa as informações de versão do

    Device Discovery Engine.



    Nesta implementação inicial a classe fornece

    apenas informações institucionais do módulo.



    Futuramente poderá incluir:



    - build;

    - commit;

    - data da compilação;

    - compatibilidade de API;

    - compatibilidade de protocolos;

    - versão mínima do Core.

    """



    name: str = MODULE_NAME

    version: str = MODULE_VERSION



    def module_name(self) -> str:

        """

        Retorna o nome do módulo.

        """



        return self.name



    def module_version(self) -> str:

        """

        Retorna a versão do módulo.

        """



        return self.version



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"name='{self.name}', "

            f"version='{self.version}')"

        )






