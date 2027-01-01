"""

Audio Copilot



Device Discovery Engine



Device registry.

"""



from dataclasses import dataclass, field



from src.discovery.models.discovered_device import (

    DiscoveredDevice,

)





@dataclass(slots=True)

class DeviceRegistry:

    """

    Registro de dispositivos descobertos pelo

    Device Discovery Engine.



    Nesta implementação inicial a classe é responsável

    apenas por armazenar os dispositivos conhecidos em

    memória.



    Futuramente será responsável por:



    - registrar novas consoles;

    - atualizar dispositivos existentes;

    - localizar consoles por ID;

    - localizar consoles por IP;

    - remover consoles;

    - sincronizar com o Discovery Engine;

    - publicar eventos de alteração;

    - manter persistência opcional.

    """



    devices: list[DiscoveredDevice] = field(default_factory=list)



    def add(self, device: DiscoveredDevice) -> None:

        """

        Adiciona um dispositivo ao registro.

        """



        self.devices.append(device)



    def remove(self, device_id: str) -> bool:

        """

        Remove um dispositivo pelo ID.



        Retorna True caso encontrado.

        """



        for index, device in enumerate(self.devices):

            if device.device_id == device_id:

                del self.devices[index]

                return True



        return False



    def clear(self) -> None:

        """

        Remove todos os dispositivos registrados.

        """



        self.devices.clear()



    def list_devices(self) -> list[DiscoveredDevice]:

        """

        Retorna todos os dispositivos registrados.

        """



        return self.devices



    def find_by_id(self, device_id: str) -> DiscoveredDevice | None:

        """

        Localiza um dispositivo pelo ID.

        """



        for device in self.devices:

            if device.device_id == device_id:

                return device



        return None



    def find_by_ip(self, ip_address: str) -> DiscoveredDevice | None:

        """

        Localiza um dispositivo pelo endereço IP.

        """



        for device in self.devices:

            if device.connection.ip_address == ip_address:

                return device



        return None



    def count(self) -> int:

        """

        Retorna a quantidade de dispositivos registrados.

        """



        return len(self.devices)



    def is_empty(self) -> bool:

        """

        Indica se o registro está vazio.

        """



        return len(self.devices) == 0



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"devices={len(self.devices)})"

        )






