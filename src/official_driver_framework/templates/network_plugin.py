"""

Template base para Official Driver Plugins que utilizam conexão de rede.



Este template centraliza toda a infraestrutura comum para plugins que

necessitam de informações de conexão (host, porta, protocolo, timeout,

etc.), evitando duplicação entre fabricantes.



Exemplos:

    - Soundcraft

    - Behringer

    - Midas

    - Allen & Heath

    - Yamaha

    - Duonn

"""



from __future__ import annotations



from abc import abstractmethod



from official_driver_framework.connection_info import OfficialConnectionInfo

from official_driver_framework.metadata import OfficialDriverMetadata

from official_driver_framework.official_driver_plugin import (

    OfficialDriverPlugin,

)

from official_driver_framework.plugin_context import PluginContext





class NetworkDriverPlugin(OfficialDriverPlugin):

    """

    Classe base para plugins que utilizam conexão de rede.



    Além das funcionalidades fornecidas por OfficialDriverPlugin,

    este template garante que exista uma configuração de conexão

    disponível para o driver.

    """



    def __init__(

        self,

        *,

        metadata: OfficialDriverMetadata,

        connection: OfficialConnectionInfo | None = None,

        context: PluginContext | None = None,

    ) -> None:

        super().__init__(

            metadata=metadata,

            context=context,

            connection=connection or OfficialConnectionInfo(),

        )



    @property

    def connection(self) -> OfficialConnectionInfo:

        """

        Informações de conexão do plugin.



        Este template garante que nunca será None.

        """

        assert self._connection is not None

        return self._connection



    @property

    def host(self) -> str:

        """Host configurado."""

        return self.connection.host



    @property

    def port(self) -> int | None:

        """Porta configurada."""

        return self.connection.port



    @property

    def protocol(self) -> str:

        """Protocolo configurado."""

        return self.connection.protocol



    @property

    def timeout(self) -> float:

        """Timeout configurado."""

        return self.connection.timeout



    @abstractmethod

    def _do_load(self) -> None:

        """

        Executa o carregamento específico do plugin.

        """



    @abstractmethod

    def _do_unload(self) -> None:

        """

        Executa o descarregamento específico do plugin.

        """



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"manufacturer={self.manufacturer!r}, "

            f"plugin={self.plugin_name!r}, "

            f"host={self.host!r}, "

            f"port={self.port!r}, "

            f"protocol={self.protocol!r}, "

            f"version={self.version!r})"

        )




