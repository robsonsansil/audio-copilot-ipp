"""
Public API history model for the Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class APIHistory:
    """
    Represents a single history entry produced by the
    Live Audio Intelligence Public API.
    """

    timestamp: datetime = field(default_factory=datetime.now)
    operation: str = ""
    success: bool = True
    message: str = ""
    details: dict[str, Any] = field(default_factory=dict)

    def is_success(self) -> bool:
        """
        Returns whether the operation completed successfully.
        """
        return self.success

    def has_details(self) -> bool:
        """
        Returns whether additional details are available.
        """
        return bool(self.details)

    def has_message(self) -> bool:
        """
        Returns whether a message is available.
        """
        return bool(self.message)

