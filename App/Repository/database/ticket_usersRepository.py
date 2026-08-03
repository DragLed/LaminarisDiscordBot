import sqlite3
from contextlib import closing


class TicketUsersRepository:
    def create_table(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS ticket_users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        ticket_id INTEGER NOT NULL,
                        user_id INTEGER NOT NULL,
                        role TEXT NOT NULL,
                        joined_at TEXT NOT NULL,

                        FOREIGN KEY (ticket_id)
                            REFERENCES tickets(id)
                            ON DELETE CASCADE,

                        UNIQUE(ticket_id, user_id)
                    )
                """)
                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_user(self, ticket_id, user_id, role, joined_at):
        with sqlite3.connect("database.db") as conn:
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO ticket_users (ticket_id, user_id, role, joined_at)
                VALUES (?, ?, ?, ?)
                """,
                (ticket_id, user_id, role, joined_at),
            )
            conn.commit()
            return cursor.lastrowid

    def check_staff_in_ticket(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM ticket_users WHERE ticket_id = ? AND role = ?",
                    (ticket_id, "staff"),
                )
                respone = cursor.fetchone()
                if respone:
                    return respone[2]
                return respone
        except Exception as e:
            print(f"Error in check_staff_in_ticket: {e}")
            raise

    def get_users(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ?
                    """, (ticket_id,))
                return cursor.fetchall()
        except Exception as e:
            print(f"Error in get_users: {e}")
            raise

    def get_author(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ? AND role = 'author'
                    """, (ticket_id,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_author: {e}")
            raise

    def get_conflict_users(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ? AND role = 'conflict'
                    """, (ticket_id,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_conflict_users: {e}")
            raise
