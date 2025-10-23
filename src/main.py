import PyQt6
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
import sys


def main():
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == main:
    main()