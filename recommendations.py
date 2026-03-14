from PyQt6.QtWidgets import QMessageBox
from database import connect


def show_recommendations():

    conn = connect()
    c = conn.cursor()

    c.execute("""
    SELECT books.title, COUNT(requests.book_id) as cnt
    FROM books
    LEFT JOIN requests
    ON books.id=requests.book_id
    GROUP BY books.id
    ORDER BY cnt DESC
    LIMIT 5
    """)

    books = c.fetchall()

    if not books:

        QMessageBox.information(
            None,
            "Рекомендации",
            "Пока нет данных"
        )
        return

    text = "ТОП-5 самых читаемых книг\n\n"

    for i, b in enumerate(books, start=1):
        text += f"{i}. {b[0]} — {b[1]} выдач\n"

    QMessageBox.information(
        None,
        "Рекомендации",
        text
    )