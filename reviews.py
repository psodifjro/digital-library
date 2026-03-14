from PyQt6.QtWidgets import *
from database import connect


class ReviewWindow(QWidget):

    def __init__(self, user, book):

        super().__init__()

        self.user = user
        self.book = book

        self.setWindowTitle("Оставить отзыв")

        layout = QVBoxLayout()

        # подпись для оценки
        layout.addWidget(QLabel("Оценка книги (1–5)"))

        self.rating = QComboBox()
        self.rating.addItems(["1", "2", "3", "4", "5"])

        layout.addWidget(self.rating)

        # подпись для комментария
        layout.addWidget(QLabel("Комментарий"))

        self.comment = QTextEdit()

        layout.addWidget(self.comment)

        save_btn = QPushButton("Сохранить отзыв")

        layout.addWidget(save_btn)

        self.setLayout(layout)

        save_btn.clicked.connect(self.save)

    def save(self):

        conn = connect()
        c = conn.cursor()

        c.execute(
            "INSERT INTO reviews(user_id,book_id,rating,comment) VALUES(?,?,?,?)",
            (
                self.user,
                self.book,
                int(self.rating.currentText()),
                self.comment.toPlainText()
            )
        )

        conn.commit()
        conn.close()

        QMessageBox.information(self, "Готово", "Отзыв сохранён")

        self.close()