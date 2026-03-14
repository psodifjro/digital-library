from PyQt6.QtWidgets import *
from database import connect
from library import LibraryWindow


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Вход")

        layout = QVBoxLayout()

        self.login = QLineEdit()
        self.password = QLineEdit()

        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        login_btn = QPushButton("Войти")
        reg_btn = QPushButton("Регистрация")

        layout.addWidget(QLabel("Логин"))
        layout.addWidget(self.login)

        layout.addWidget(QLabel("Пароль"))
        layout.addWidget(self.password)

        layout.addWidget(login_btn)
        layout.addWidget(reg_btn)

        self.setLayout(layout)

        login_btn.clicked.connect(self.login_user)
        reg_btn.clicked.connect(self.open_register)

    def login_user(self):

        conn = connect()
        c = conn.cursor()

        c.execute(
            "SELECT id, login FROM users WHERE login=? AND password=?",
            (self.login.text(), self.password.text())
        )

        user = c.fetchone()

        if user:

            user_id = user[0]
            login = user[1]

            self.lib = LibraryWindow(user_id, login)
            self.lib.show()
            self.close()

        else:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")

    def open_register(self):

        self.reg = RegisterWindow()
        self.reg.show()


class RegisterWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Регистрация")

        layout = QVBoxLayout()

        self.name = QLineEdit()
        self.login = QLineEdit()
        self.password = QLineEdit()
        self.card = QLineEdit()

        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        btn = QPushButton("Создать пользователя")

        layout.addWidget(QLabel("ФИО"))
        layout.addWidget(self.name)

        layout.addWidget(QLabel("Логин"))
        layout.addWidget(self.login)

        layout.addWidget(QLabel("Пароль"))
        layout.addWidget(self.password)

        layout.addWidget(QLabel("Номер читательского билета"))
        layout.addWidget(self.card)

        layout.addWidget(btn)

        self.setLayout(layout)

        btn.clicked.connect(self.create_user)

    def create_user(self):

        conn = connect()
        c = conn.cursor()

        try:

            c.execute(
                "INSERT INTO users(name,login,password,card_number) VALUES(?,?,?,?)",
                (
                    self.name.text(),
                    self.login.text(),
                    self.password.text(),
                    self.card.text()
                )
            )

            conn.commit()

            QMessageBox.information(self, "OK", "Пользователь создан")
            self.close()

        except:
            QMessageBox.warning(self, "Ошибка", "Логин уже существует")