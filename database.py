import sqlite3

DB_NAME = "study.db"


def conn():
    return sqlite3.connect(DB_NAME)


def create_tables():
    c = conn()
    cur = c.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        telegram_id INTEGER PRIMARY KEY,
        username TEXT,
        xp INTEGER DEFAULT 0,
        level INTEGER DEFAULT 1
    )
    """)

    c.commit()
    c.close()


def add_user(user_id, username):
    c = conn()
    cur = c.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO users (telegram_id, username)
    VALUES (?, ?)
    """, (user_id, username))

    c.commit()
    c.close()


def add_xp(user_id, xp):
    c = conn()
    cur = c.cursor()

    cur.execute("""
    UPDATE users
    SET xp = xp + ?
    WHERE telegram_id = ?
    """, (xp, user_id))

    c.commit()
    c.close()


def get_user(user_id):
    c = conn()
    cur = c.cursor()

    cur.execute("""
    SELECT xp, level, username
    FROM users
    WHERE telegram_id = ?
    """, (user_id,))

    data = cur.fetchone()
    c.close()

    return data


def update_level(user_id):
    c = conn()
    cur = c.cursor()

    cur.execute("""
    UPDATE users
    SET level = (xp / 100) + 1
    WHERE telegram_id = ?
    """, (user_id,))

    c.commit()
    c.close()


def leaderboard():
    c = conn()
    cur = c.cursor()

    cur.execute("""
    SELECT username, xp
    FROM users
    ORDER BY xp DESC
    LIMIT 10
    """)

    data = cur.fetchall()
    c.close()

    return data