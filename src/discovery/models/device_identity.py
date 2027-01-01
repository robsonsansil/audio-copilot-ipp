"""

Audio Copilot



Device Discovery Engine



Device identity model.

"""



from dataclasses import dataclass



from src.discovery.enums.protocol_type import ProtocolType





@dataclass(slots=True)

class DeviceIdentity:

    """

    Representa a identidade de uma console descoberta

    pelo Device Discovery Engine.



    Esta classe reúne as informações utilizadas para

    identificar unicamente um equipamento encontrado

    durante o processo de descoberta.



    Futuramente estes dados poderão ser obtidos através

    de protocolos de descoberta, Official Drivers e

    mecanismos de identificação específicos de cada

    fabricante.

    """



    manufacturer: str = ""

    family: str = ""

    model: str = ""

    firmware: str = ""

    serial_number: str = ""

    protocol: ProtocolType = ProtocolType.MANUAL



    def full_name(self) -> str:

        """

        Retorna o nome completo da console.

        """



        parts = [

            self.manufacturer,

            self.family,

            self.model,

        ]



        return " ".join(part for part in parts if part)



    def has_serial_number(self) -> bool:

        """

        Indica se a console possui número de série.

        """



        return bool(self.serial_number)



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}', "

            f"model='{self.model}', "

            f"firmware='{self.firmware}', "

            f"serial_number='{self.serial_number}', "

            f"protocol='{self.protocol.value}')"

        )






