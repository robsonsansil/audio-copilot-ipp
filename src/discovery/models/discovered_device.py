"""

Audio Copilot



Device Discovery Engine



Discovered device model.

"""



from dataclasses import dataclass, field

from uuid import uuid4



from src.discovery.models.connection_info import ConnectionInfo

from src.discovery.models.device_identity import DeviceIdentity

from src.discovery.models.device_status import DeviceStatus





@dataclass(slots=True)

class DiscoveredDevice:

    """

    Representa uma console descoberta pelo

    Device Discovery Engine.



    Esta classe agrega todas as informações conhecidas

    sobre um dispositivo encontrado durante o processo

    de descoberta.



    Futuramente esta classe será utilizada pelo:



    - Device Registry;

    - Driver Resolver;

    - Driver Loader;

    - Connection Manager;

    - Health Monitor;

    - Event Publisher.

    """



    device_id: str = field(default_factory=lambda: str(uuid4()))

    identity: DeviceIdentity = field(default_factory=DeviceIdentity)

    connection: ConnectionInfo = field(default_factory=ConnectionInfo)

    status: DeviceStatus = field(default_factory=DeviceStatus)



    def manufacturer(self) -> str:

        """

        Retorna o fabricante da console.

        """



        return self.identity.manufacturer



    def family(self) -> str:

        """

        Retorna a família da console.

        """



        return self.identity.family



    def model(self) -> str:

        """

        Retorna o modelo da console.

        """



        return self.identity.model



    def full_name(self) -> str:

        """

        Retorna o nome completo da console.

        """



        return self.identity.full_name()



    def endpoint(self) -> str:

        """

        Retorna o endpoint da conexão.

        """



        return self.connection.endpoint()



    def is_connected(self) -> bool:

        """

        Indica se a console encontra-se conectada.

        """



        return self.status.is_connected()



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"device_id='{self.device_id}', "

            f"manufacturer='{self.identity.manufacturer}', "

            f"family='{self.identity.family}', "

            f"model='{self.identity.model}', "

            f"endpoint='{self.connection.endpoint()}', "

            f"connection_state='{self.status.connection_state.value}')"

        )






