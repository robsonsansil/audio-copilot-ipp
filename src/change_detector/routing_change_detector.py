"""
Audio Copilot

Detector de
alterações de
roteamento.
"""

from __future__ import annotations

from dataclasses import (
    asdict,
    is_dataclass,
)
from typing import (
    Any,
)

from change_detector.change_category import (
    ChangeCategory,
)

from console_snapshot.routing_snapshot import (
    RoutingSnapshot,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)
from state_synchronizer.change_set import (
    ChangeSet,
)
from state_synchronizer.change_type import (
    ChangeType,
)


class RoutingChangeDetector:
    """
    Detecta alterações
    entre dois
    RoutingSnapshot.
    """

    def detect(
        self,
        previous: RoutingSnapshot,
        current: RoutingSnapshot,
    ) -> ChangeSet:
        """
        Detecta todas as
        alterações de
        roteamento.
        """

        changes = (
            ChangeSet()
        )

        sections = (
            "inputs",
            "outputs",
            "channel_routes",
            "bus_routes",
            "fx_routes",
            "matrix_routes",
            "monitor_routes",
            "aux_routes",
            "dca_routes",
            "mute_groups",
        )

        for section in sections:

            previous_dict = (
                self._to_dict(
                    getattr(
                        previous,
                        section,
                        {},
                    ),
                )
            )

            current_dict = (
                self._to_dict(
                    getattr(
                        current,
                        section,
                        {},
                    ),
                )
            )

            self._compare_dicts(
                section=section,
                previous=previous_dict,
                current=current_dict,
                changes=changes,
            )

        return (
            changes
        )

    def has_changes(
        self,
        previous: RoutingSnapshot,
        current: RoutingSnapshot,
    ) -> bool:
        """
        Indica se houve
        alterações.
        """

        return (
            self.detect(
                previous,
                current,
            ).has_changes
        )

    def category(
        self,
    ) -> ChangeCategory:
        """
        Categoria do
        detector.
        """

        return (
            ChangeCategory.ROUTING
        )

    def _compare_dicts(
        self,
        section: str,
        previous: dict[str, Any],
        current: dict[str, Any],
        changes: ChangeSet,
    ) -> None:
        """
        Compara dois
        dicionários.
        """

        keys = (
            set(previous)
            | set(current)
        )

        for key in sorted(
            keys,
        ):

            old = (
                previous.get(
                    key,
                )
            )

            new = (
                current.get(
                    key,
                )
            )

            if old == new:
                continue

            if key not in previous:

                changes.add(
                    ChangeRecord(
                        object_type=self.category().value,
                        object_name=f"{section}.{key}",
                        property_name="",
                        change_type=ChangeType.CREATED,
                        old_value=None,
                        new_value=new,
                    ),
                )

                continue

            if key not in current:

                changes.add(
                    ChangeRecord(
                        object_type=self.category().value,
                        object_name=f"{section}.{key}",
                        property_name="",
                        change_type=ChangeType.REMOVED,
                        old_value=old,
                        new_value=None,
                    ),
                )

                continue

            changes.add(
                ChangeRecord(
                    object_type=self.category().value,
                    object_name=f"{section}.{key}",
                    property_name="",
                    change_type=ChangeType.UPDATED,
                    old_value=old,
                    new_value=new,
                ),
            )

    def _to_dict(
        self,
        value: Any,
    ) -> dict[str, Any]:
        """
        Converte um
        objeto em
        dicionário.
        """

        if value is None:
            return {}

        if isinstance(
            value,
            dict,
        ):
            return value

        if is_dataclass(
            value,
        ):
            return asdict(
                value,
            )

        if hasattr(
            value,
            "__dict__",
        ):
            return dict(
                value.__dict__,
            )

        return {}

