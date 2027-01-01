from PySide6.QtWidgets import QApplication

from frontend.dialogs.preset_dialog import PresetDialog


def main():

    app = QApplication([])

    dialog = PresetDialog()

    dialog.exec()


if __name__ == "__main__":
    main()



