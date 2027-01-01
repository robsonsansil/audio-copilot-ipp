"""
Audio Copilot 

Detector de consoles
de áudio.
"""

from __future__ import annotations

from console.console import (
    Console,
)
from console.console_capabilities import (
    ConsoleCapabilities,
)
from console.console_family import (
    ConsoleFamily,
)
from console.console_model import (
    ConsoleModel,
)
from console.hardware_profile import (
    HardwareProfile,
)
from console.manufacturer import (
    Manufacturer,
)


class ConsoleDetector:
    """
    Responsável por identificar
    automaticamente o console
    utilizado a partir de um
    Snapshot ou outro conjunto
    de dados.
    """

    def detect(
        self,
        snapshot: dict | None,
    ) -> Console | None:
        """
        Identifica o console.

        Retorna um objeto
        Console quando a
        identificação for
        possível.
        """

        if not snapshot:
            return None

        model_name = (
            snapshot.get(
                "model",
                "",
            )
            .strip()
            .upper()
        )

        manufacturer_name = (
            snapshot.get(
                "manufacturer",
                "",
            )
            .strip()
            .upper()
        )

        if (
            manufacturer_name
            == "SOUNDCRAFT"
        ):

            if model_name == "UI24R":
                return self._create_ui24r()

            if model_name == "UI16":
                return self._create_ui16()

            if model_name == "UI12":
                return self._create_ui12()

        return None

    def _create_ui24r(
        self,
    ) -> Console:
        """
        Cria um objeto
        representando a
        Soundcraft Ui24R.
        """

        return Console(
            model=ConsoleModel(
                name="Ui24R",
                manufacturer=Manufacturer.SOUNDCRAFT,
                family=ConsoleFamily.UI,
            ),
            hardware=HardwareProfile(
                input_channels=24,
                aux_buses=10,
                fx_engines=4,
                fx_returns=4,
                matrix_buses=0,
                dca_groups=0,
                mute_groups=6,
                main_outputs=2,
                monitor_outputs=10,
                headphone_outputs=1,
                usb_inputs=32,
                usb_outputs=32,
                ethernet_ports=1,
                midi_ports=0,
                local_preamps=20,
                digital_inputs=2,
                digital_outputs=2,
                stereo_channels=2,
            ),
            capabilities=ConsoleCapabilities(
                supports_snapshot=True,
                supports_scenes=True,
                supports_websocket=True,
                supports_usb_audio=True,
                supports_multitrack=True,
                supports_remote_control=True,
            ),
        )

    def _create_ui16(
        self,
    ) -> Console:
        """
        Cria um objeto
        representando a
        Soundcraft Ui16.
        """

        return Console(
            model=ConsoleModel(
                name="Ui16",
                manufacturer=Manufacturer.SOUNDCRAFT,
                family=ConsoleFamily.UI,
            ),
            hardware=HardwareProfile(
                input_channels=16,
                aux_buses=8,
                fx_engines=4,
                fx_returns=4,
                matrix_buses=0,
                dca_groups=0,
                mute_groups=6,
                main_outputs=2,
                monitor_outputs=8,
                headphone_outputs=1,
                usb_inputs=18,
                usb_outputs=18,
                ethernet_ports=1,
                midi_ports=0,
                local_preamps=16,
                digital_inputs=2,
                digital_outputs=2,
                stereo_channels=2,
            ),
            capabilities=ConsoleCapabilities(
                supports_snapshot=True,
                supports_scenes=True,
                supports_websocket=True,
                supports_usb_audio=True,
                supports_multitrack=True,
                supports_remote_control=True,
            ),
        )

    def _create_ui12(
        self,
    ) -> Console:
        """
        Cria um objeto
        representando a
        Soundcraft Ui12.
        """

        return Console(
            model=ConsoleModel(
                name="Ui12",
                manufacturer=Manufacturer.SOUNDCRAFT,
                family=ConsoleFamily.UI,
            ),
            hardware=HardwareProfile(
                input_channels=12,
                aux_buses=8,
                fx_engines=4,
                fx_returns=4,
                matrix_buses=0,
                dca_groups=0,
                mute_groups=6,
                main_outputs=2,
                monitor_outputs=8,
                headphone_outputs=1,
                usb_inputs=14,
                usb_outputs=14,
                ethernet_ports=1,
                midi_ports=0,
                local_preamps=12,
                digital_inputs=2,
                digital_outputs=2,
                stereo_channels=2,
            ),
            capabilities=ConsoleCapabilities(
                supports_snapshot=True,
                supports_scenes=True,
                supports_websocket=True,
                supports_usb_audio=True,
                supports_multitrack=True,
                supports_remote_control=True,
            ),
        )

