from PyQt6.QtWidgets import *
from database import connect


class AdminWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Добавить книгу")

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Название книги"))
        self.title = QLineEdit()

        layout.addWidget(self.title)

        layout.addWidget(QLabel("Автор"))
        self.author = QLineEdit()

        layout.addWidget(self.author)

        layout.addWidget(QLabel("Год выпуска"))
        self.year = QLineEdit()

        layout.addWidget(self.year)

        layout.addWidget(QLabel("Жанр"))
        self.genre = QLineEdit()

        layout.addWidget(self.genre)

        btn = QPushButton("Добавить книгу")

        layout.addWidget(btn)

        self.setLayout(layout)

        btn.clicked.connect(self.add_book)

    def add_book(self):

        conn = connect()
        c = conn.cursor()

        c.execute(
            "INSERT INTO books(title,author,year,genre,available) VALUES(?,?,?,?,1)",
            (
                self.title.text(),
                self.author.text(),
                self.year.text(),
                self.genre.text()
            )
        )

        conn.commit()

        QMessageBox.information(self, "OK", "Книга добавлена")