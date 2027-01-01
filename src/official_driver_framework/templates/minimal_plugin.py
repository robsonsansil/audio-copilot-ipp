"""

Template base para Official Driver Plugins que não necessitam de

informações de conexão.



Este template é destinado a fabricantes cujo plugin apenas fornece

metadados, capacidades e ciclo de vida, sem exigir configuração de

transporte ou conexão de rede.



Exemplos:

    - Waves

    - Mackie

    - Roland

    - PreSonus

    - Avid

    - SSL

    - DiGiCo

"""



from __future__ import annotations



from abc import abstractmethod



from official_driver_framework.metadata import OfficialDriverMetadata

from official_driver_framework.official_driver_plugin import (

    OfficialDriverPlugin,

)

from official_driver_framework.plugin_context import PluginContext





class MinimalDriverPlugin(OfficialDriverPlugin):

    """

    Implementação base para plugins sem informações de conexão.



    O ciclo de vida é herdado de OfficialDriverPlugin. As subclasses

    implementam apenas a lógica específica de carregamento e descarregamento.

    """



    def __init__(

        self,

        *,

        metadata: OfficialDriverMetadata,

        context: PluginContext | None = None,

    ) -> None:

        super().__init__(

            metadata=metadata,

            context=context,

            connection=None,

        )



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

            f"version={self.version!r})"

        )




