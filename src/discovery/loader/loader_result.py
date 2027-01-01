"""

Audio Copilot



Device Discovery Engine



Driver loader result.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class LoaderResult:

    """

    Representa o resultado produzido pelo processo de

    carregamento de Official Drivers.



    Esta implementação inicial reúne apenas as

    informações básicas geradas pelo Driver Loader.



    Futuramente esta classe poderá incluir:



    - tempo de carregamento;

    - versão do driver;

    - fabricante suportado;

    - família suportada;

    - recursos disponibilizados;

    - mensagens de diagnóstico;

    - detalhes de falhas no carregamento.

    """



    driver_name: str = ""

    loaded: bool = False

    message: str = ""



    def has_driver(self) -> bool:

        """

        Indica se um driver foi informado.

        """



        return bool(self.driver_name)



    def is_loaded(self) -> bool:

        """

        Indica se o driver foi carregado com sucesso.

        """



        return self.loaded



    def reset(self) -> None:

        """

        Reinicia o resultado do carregamento.

        """



        self.driver_name = ""

        self.loaded = False

        self.message = ""



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"driver_name='{self.driver_name}', "

            f"loaded={self.loaded}, "

            f"message='{self.message}')"

        )






