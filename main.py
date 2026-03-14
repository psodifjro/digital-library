import sys
from PyQt6.QtWidgets import QApplication
from database import create_tables
from auth import LoginWindow

def main():

    create_tables()

    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()