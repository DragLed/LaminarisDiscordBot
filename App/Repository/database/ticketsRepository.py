import sqlite3
from contextlib import closing


class TicketsRepository:
    def create_table(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS tickets (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        guild_id INTEGER NOT NULL,
                        channel_id INTEGER NOT NULL UNIQUE,
                        author_id INTEGER NOT NULL,
                        type TEXT NOT NULL,
                        status TEXT NOT NULL,
                        created_at TEXT NOT NULL,
                        closed_at TEXT,
                        closed_by INTEGER
                    )
                """)
                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_ticket(self, guild_id, channel_id, author_id, ticket_type, status, created_at):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO tickets (guild_id, channel_id, author_id, type, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                    (guild_id, channel_id, author_id, ticket_type, status, created_at),
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Error in add_ticket: {e}")
            raise

    def close_ticket(self, id, closed_at, closed_by, status):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM tickets WHERE id = ?", (id,))
                ticket = cursor.fetchone()
                if ticket:
                    cursor.execute(
                        """
                    UPDATE tickets
                    SET closed_at = ?, closed_by = ?, status = ?
                    WHERE id = ?
                    """,
                        (closed_at, closed_by, status, id),
                    )
                    conn.commit()
                    return True
                return False
        except Exception as e:
            print(f"Error in close_ticket: {e}")
            raise

    def get_tickets(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM tickets")
                return cursor.fetchall()
        except Exception as e:
            print(f"Error in get_tickets: {e}")
            raise

    def get_ticket_by_channel(self, channel_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM tickets WHERE channel_id = ?", (channel_id,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_ticket_by_channel: {e}")
            raise

    def count_tickets(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM tickets")
                return cursor.fetchone()[0]
        except Exception as e:
            print(f"Error in count_tickets: {e}")
            raise

    def delete_ticket(self, id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM tickets WHERE id = ?", (id,))
                conn.commit()
        except Exception as e:
            print(f"Error in delete_ticket: {e}")
            raise

    def get_ticket(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_ticket: {e}")
            raise
