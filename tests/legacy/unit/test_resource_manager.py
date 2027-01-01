from PySide6.QtWidgets import QApplication

from utils.resource_manager import ResourceManager

app = QApplication([])

print(
    ResourceManager.icon(
        "actions",
        "save",
    )
)

print(
    ResourceManager.pixmap(
        "instruments",
        "violao",
    )
)

print(
    ResourceManager.logo(
        "audio_copilot",
    )
)



