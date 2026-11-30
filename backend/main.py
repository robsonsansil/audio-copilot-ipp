"""
Audio Copilot IPP

Ponto de entrada da aplicação.
"""

from app.application import Application


def main():
    app = Application()
    app.run()


if __name__ == "__main__":
    main()