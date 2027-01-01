"""
Audio Copilot

Comparador de
Console
Snapshots.
"""

from __future__ import annotations

from console_snapshot.console_snapshot import (
    ConsoleSnapshot,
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


class SnapshotComparer:
    """
    Compara dois
    ConsoleSnapshot
    e produz um
    conjunto de
    alterações.
    """

    def compare(
        self,
        previous: ConsoleSnapshot,
        current: ConsoleSnapshot,
    ) -> ChangeSet:
        """
        Compara dois
        snapshots.
        """

        changes = (
            ChangeSet()
        )

        self._compare_mapping(
            "channel",
            previous.channels,
            current.channels,
            changes,
        )

        self._compare_mapping(
            "bus",
            previous.buses,
            current.buses,
            changes,
        )

        self._compare_mapping(
            "fx",
            previous.fx,
            current.fx,
            changes,
        )

        self._compare_mapping(
            "processor",
            previous.processors,
            current.processors,
            changes,
        )

        self._compare_mapping(
            "scene",
            previous.scenes,
            current.scenes,
            changes,
        )

        self._compare_mapping(
            "global",
            previous.globals,
            current.globals,
            changes,
        )

        return changes

    def has_changes(
        self,
        previous: ConsoleSnapshot,
        current: ConsoleSnapshot,
    ) -> bool:
        """
        Indica se há
        diferenças entre
        os snapshots.
        """

        return bool(
            self.compare(
                previous,
                current,
            ),
        )

    def _compare_mapping(
        self,
        object_type: str,
        previous: dict,
        current: dict,
        changes: ChangeSet,
    ) -> None:
        """
        Compara dois
        dicionários.
        """

        keys = (
            set(previous.keys())
            | set(current.keys())
        )

        for key in sorted(
            keys,
        ):

            in_previous = (
                key in previous
            )

            in_current = (
                key in current
            )

            if (
                not in_previous
            ):
                changes.add(
                    ChangeRecord(
                        object_type=(
                            object_type
                        ),
                        object_name=key,
                        change_type=(
                            ChangeType.CREATED
                        ),
                        new_value=(
                            current[key]
                        ),
                    ),
                )

                continue

            if (
                not in_current
            ):
                changes.add(
                    ChangeRecord(
                        object_type=(
                            object_type
                        ),
                        object_name=key,
                        change_type=(
                            ChangeType.REMOVED
                        ),
                        old_value=(
                            previous[key]
                        ),
                    ),
                )

                continue

            if (
                previous[key]
                != current[key]
            ):
                changes.add(
                    ChangeRecord(
                        object_type=(
                            object_type
                        ),
                        object_name=key,
                        change_type=(
                            ChangeType.UPDATED
                        ),
                        old_value=(
                            previous[key]
                        ),
                        new_value=(
                            current[key]
                        ),
                    ),
                )

