from PyQt6.QtWidgets import *
from database import connect
from admin import AdminWindow
from reviews import ReviewWindow
from recommendations import show_recommendations


class LibraryWindow(QWidget):

    def __init__(self, user_id, login):
        super().__init__()

        self.user_id = user_id
        self.login = login

        self.setWindowTitle("Каталог книг")

        layout = QVBoxLayout()

        # поиск
        self.search = QLineEdit()
        self.search.setPlaceholderText("Поиск по названию книги")
        layout.addWidget(self.search)

        # фильтр жанров
        self.filter = QComboBox()
        layout.addWidget(self.filter)

        # таблица
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Название", "Автор", "Год", "Жанр", "Рейтинг", "Статус"]
        )

        layout.addWidget(self.table)

        # кнопки
        btn_layout = QHBoxLayout()

        take_btn = QPushButton("Взять")
        return_btn = QPushButton("Вернуть")
        review_btn = QPushButton("Отзыв")
        rec_btn = QPushButton("Рекомендации")
        admin_btn = QPushButton("Добавить книгу")

        btn_layout.addWidget(take_btn)
        btn_layout.addWidget(return_btn)
        btn_layout.addWidget(review_btn)
        btn_layout.addWidget(rec_btn)
        btn_layout.addWidget(admin_btn)

        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # скрыть кнопку администратора
        if self.login != "admin":
            admin_btn.hide()

        # события
        take_btn.clicked.connect(self.take_book)
        return_btn.clicked.connect(self.return_book)
        review_btn.clicked.connect(self.review)
        rec_btn.clicked.connect(self.recommend)
        admin_btn.clicked.connect(self.open_admin)

        self.search.textChanged.connect(self.load_books)
        self.filter.currentIndexChanged.connect(self.load_books)

        self.load_genres()
        self.load_books()

    def load_genres(self):

        conn = connect()
        c = conn.cursor()

        self.filter.clear()
        self.filter.addItem("Все жанры")

        c.execute("SELECT DISTINCT genre FROM books")
        genres = c.fetchall()

        for g in genres:
            self.filter.addItem(g[0])

        conn.close()

    def load_books(self):

        conn = connect()
        c = conn.cursor()

        search = self.search.text()
        genre = self.filter.currentText()

        query = """
        SELECT books.*, AVG(reviews.rating)
        FROM books
        LEFT JOIN reviews
        ON books.id = reviews.book_id
        WHERE books.title LIKE ?
        GROUP BY books.id
        """

        search_pattern = f"%{search}%"

        c.execute(query, (search_pattern,))
        books = c.fetchall()

        if genre != "Все жанры":
            books = [b for b in books if b[4] == genre]

        self.table.setRowCount(len(books))

        for row, b in enumerate(books):

            rating = b[6]

            if rating is None:
                rating = "—"
            else:
                rating = round(rating, 1)

            status = "Доступна" if b[5] == 1 else "Занята"

            self.table.setItem(row, 0, QTableWidgetItem(str(b[0])))
            self.table.setItem(row, 1, QTableWidgetItem(str(b[1])))
            self.table.setItem(row, 2, QTableWidgetItem(str(b[2])))
            self.table.setItem(row, 3, QTableWidgetItem(str(b[3])))
            self.table.setItem(row, 4, QTableWidgetItem(str(b[4])))
            self.table.setItem(row, 5, QTableWidgetItem(str(rating)))
            self.table.setItem(row, 6, QTableWidgetItem(status))

        conn.close()

    def selected_book(self):

        row = self.table.currentRow()

        if row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите книгу")
            return None

        item = self.table.item(row, 0)

        if item is None or item.text() == "":
            QMessageBox.warning(self, "Ошибка", "Некорректная строка таблицы")
            return None

        return int(item.text())

    def take_book(self):

        book = self.selected_book()

        if not book:
            return

        conn = connect()
        c = conn.cursor()

        c.execute("SELECT available FROM books WHERE id=?", (book,))
        available = c.fetchone()[0]

        if available:

            c.execute("UPDATE books SET available=0 WHERE id=?", (book,))

        else:

            c.execute("SELECT COUNT(*) FROM requests WHERE book_id=?", (book,))
            pos = c.fetchone()[0] + 1

            c.execute(
                "INSERT INTO requests(user_id,book_id,queue_pos) VALUES(?,?,?)",
                (self.user_id, book, pos)
            )

            QMessageBox.information(self, "Очередь", f"Вы в очереди №{pos}")

        conn.commit()
        conn.close()

        self.load_books()

    def return_book(self):

        book = self.selected_book()

        if not book:
            return

        conn = connect()
        c = conn.cursor()

        c.execute("UPDATE books SET available=1 WHERE id=?", (book,))

        # уведомление следующего пользователя
        c.execute(
            "SELECT user_id FROM requests WHERE book_id=? ORDER BY queue_pos LIMIT 1",
            (book,)
        )

        next_user = c.fetchone()

        if next_user:

            QMessageBox.information(
                self,
                "Очередь",
                "Книга доступна для следующего пользователя в очереди"
            )

        conn.commit()
        conn.close()

        self.load_books()

    def review(self):

        book = self.selected_book()

        if not book:
            return

        self.rev = ReviewWindow(self.user_id, book)
        self.rev.show()

    def recommend(self):

        show_recommendations()

    def open_admin(self):

        self.admin = AdminWindow()
        self.admin.show()