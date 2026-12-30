"""Modelo canônico de capabilities da Mackie."""

from dataclasses import dataclass

from official_driver_framework import OfficialCapabilities, OfficialCapability


@dataclass(frozen=True)
class MackieCapabilityInfo(OfficialCapability):
    supports_snapshots: bool = False
    supports_scenes: bool = False
    supports_dca: bool = False
    supports_groups: bool = False
    supports_recording: bool = False
    supports_remote_control: bool = False
    supports_usb_recording: bool = False


def build_default_capabilities(
    *,
    snapshots: bool = False,
    scenes: bool = False,
    dca: bool = False,
    groups: bool = False,
    recording: bool = False,
    remote_control: bool = False,
    usb_recording: bool = False,
) -> OfficialCapabilities:
    return OfficialCapabilities(
        items=(
            MackieCapabilityInfo(_name="snapshots", _supported=snapshots, aliases=("scenes",), supports_snapshots=snapshots),
            MackieCapabilityInfo(_name="scenes", _supported=scenes, supports_scenes=scenes),
            MackieCapabilityInfo(_name="dca", _supported=dca, supports_dca=dca),
            MackieCapabilityInfo(_name="groups", _supported=groups, supports_groups=groups),
            MackieCapabilityInfo(_name="recording", _supported=recording, supports_recording=recording),
            MackieCapabilityInfo(_name="remote_control", _supported=remote_control, supports_remote_control=remote_control),
            MackieCapabilityInfo(_name="usb_recording", _supported=usb_recording, supports_usb_recording=usb_recording),
        )
    )
