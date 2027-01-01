"""
Audio Copilot 

Define os modelos de
consoles suportados
pelo sistema.
"""

from dataclasses import (
    dataclass,
)

from console.console_family import (
    ConsoleFamily,
)
from console.manufacturer import (
    Manufacturer,
)


@dataclass(
    frozen=True,
    slots=True,
)
class ConsoleModel:
    """
    Representa um modelo
    de console de áudio.
    """

    name: str

    manufacturer: Manufacturer

    family: ConsoleFamily

    def __str__(
        self,
    ) -> str:
        """
        Retorna o nome
        do modelo.
        """

        return self.name


#
# Soundcraft
#

UI12 = ConsoleModel(
    name="Ui12",
    manufacturer=Manufacturer.SOUNDCRAFT,
    family=ConsoleFamily.UI,
)

UI16 = ConsoleModel(
    name="Ui16",
    manufacturer=Manufacturer.SOUNDCRAFT,
    family=ConsoleFamily.UI,
)

UI24R = ConsoleModel(
    name="Ui24R",
    manufacturer=Manufacturer.SOUNDCRAFT,
    family=ConsoleFamily.UI,
)

#
# Behringer
#

X32 = ConsoleModel(
    name="X32",
    manufacturer=Manufacturer.BEHRINGER,
    family=ConsoleFamily.X32,
)

X32_COMPACT = ConsoleModel(
    name="X32 Compact",
    manufacturer=Manufacturer.BEHRINGER,
    family=ConsoleFamily.X32,
)

X32_PRODUCER = ConsoleModel(
    name="X32 Producer",
    manufacturer=Manufacturer.BEHRINGER,
    family=ConsoleFamily.X32,
)

X32_RACK = ConsoleModel(
    name="X32 Rack",
    manufacturer=Manufacturer.BEHRINGER,
    family=ConsoleFamily.X32,
)

WING = ConsoleModel(
    name="Wing",
    manufacturer=Manufacturer.BEHRINGER,
    family=ConsoleFamily.WING,
)

#
# Allen & Heath
#

SQ5 = ConsoleModel(
    name="SQ-5",
    manufacturer=Manufacturer.ALLEN_HEATH,
    family=ConsoleFamily.SQ,
)

SQ6 = ConsoleModel(
    name="SQ-6",
    manufacturer=Manufacturer.ALLEN_HEATH,
    family=ConsoleFamily.SQ,
)

SQ7 = ConsoleModel(
    name="SQ-7",
    manufacturer=Manufacturer.ALLEN_HEATH,
    family=ConsoleFamily.SQ,
)

CQ18T = ConsoleModel(
    name="CQ-18T",
    manufacturer=Manufacturer.ALLEN_HEATH,
    family=ConsoleFamily.CQ,
)

AVANTIS = ConsoleModel(
    name="Avantis",
    manufacturer=Manufacturer.ALLEN_HEATH,
    family=ConsoleFamily.AVANTIS,
)

#
# Yamaha
#

TF1 = ConsoleModel(
    name="TF1",
    manufacturer=Manufacturer.YAMAHA,
    family=ConsoleFamily.TF,
)

TF3 = ConsoleModel(
    name="TF3",
    manufacturer=Manufacturer.YAMAHA,
    family=ConsoleFamily.TF,
)

TF5 = ConsoleModel(
    name="TF5",
    manufacturer=Manufacturer.YAMAHA,
    family=ConsoleFamily.TF,
)

DM3 = ConsoleModel(
    name="DM3",
    manufacturer=Manufacturer.YAMAHA,
    family=ConsoleFamily.DM,
)

DM3_D = ConsoleModel(
    name="DM3-D",
    manufacturer=Manufacturer.YAMAHA,
    family=ConsoleFamily.DM,
)

