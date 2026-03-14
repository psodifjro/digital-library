import sqlite3

DB_NAME = "library.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():

    conn = connect()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        login TEXT UNIQUE,
        password TEXT,
        card_number TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        year INTEGER,
        genre TEXT,
        available INTEGER
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        book_id INTEGER,
        queue_pos INTEGER
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS reviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        book_id INTEGER,
        rating INTEGER,
        comment TEXT
    )
    """)

    # Проверяем существует ли администратор
    c.execute("SELECT * FROM users WHERE login='admin'")
    admin = c.fetchone()

    if admin is None:

        c.execute(
            "INSERT INTO users(name,login,password,card_number) VALUES(?,?,?,?)",
            (
                "Библиотекарь",
                "admin",
                "admin123",
                "000"
            )
        )

    conn.commit()
    conn.close()