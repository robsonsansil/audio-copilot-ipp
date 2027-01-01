"""
Audio Copilot

Detector de
alterações das
saídas.
"""

from __future__ import annotations

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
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


class OutputChangeDetector:
    """
    Detecta alterações
    ocorridas nas
    saídas da mesa.
    """

    def detect(
        self,
        previous: dict,
        current: dict,
    ) -> ChangeSet:
        """
        Detecta as
        alterações entre
        dois conjuntos
        de saídas.
        """

        changes = (
            ChangeSet()
        )

        keys = (
            set(previous.keys())
            | set(current.keys())
        )

        for key in sorted(
            keys,
        ):

            if (
                key
                not in previous
            ):
                changes.add(
                    self._create_record(
                        key,
                        ChangeType.CREATED,
                        None,
                        current[key],
                    ),
                )

                continue

            if (
                key
                not in current
            ):
                changes.add(
                    self._create_record(
                        key,
                        ChangeType.REMOVED,
                        previous[key],
                        None,
                    ),
                )

                continue

            if (
                previous[key]
                != current[key]
            ):
                changes.add(
                    self._create_record(
                        key,
                        ChangeType.UPDATED,
                        previous[key],
                        current[key],
                    ),
                )

        return changes

    def has_changes(
        self,
        previous: dict,
        current: dict,
    ) -> bool:
        """
        Indica se houve
        alterações.
        """

        return bool(
            self.detect(
                previous,
                current,
            ),
        )

    def category(
        self,
    ) -> ChangeCategory:
        """
        Retorna a
        categoria do
        detector.
        """

        return (
            ChangeCategory.OUTPUT
        )

    def severity(
        self,
        property_name: str,
    ) -> ChangeSeverity:
        """
        Retorna a
        severidade da
        alteração.
        """

        critical = {
            "main",
            "hardware_output",
        }

        high = {
            "streaming",
            "broadcast",
        }

        medium = {
            "usb",
            "monitor",
            "headphone",
        }

        if (
            property_name
            in critical
        ):
            return (
                ChangeSeverity.CRITICAL
            )

        if (
            property_name
            in high
        ):
            return (
                ChangeSeverity.HIGH
            )

        if (
            property_name
            in medium
        ):
            return (
                ChangeSeverity.MEDIUM
            )

        return (
            ChangeSeverity.LOW
        )

    def _create_record(
        self,
        name: str,
        change_type: ChangeType,
        old_value: object,
        new_value: object,
    ) -> ChangeRecord:
        """
        Cria um registro
        de alteração.
        """

        return ChangeRecord(
            object_type=(
                self.category()
            ),
            object_name=name,
            change_type=(
                change_type
            ),
            old_value=old_value,
            new_value=new_value,
        )

