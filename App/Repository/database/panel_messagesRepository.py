import sqlite3
from contextlib import closing


class PanelMessagesRepository:
    def create_table(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS panel_messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        guild_id INTEGER NOT NULL,
                        channel_id INTEGER NOT NULL,
                        message_id INTEGER NOT NULL UNIQUE,
                        panel_type TEXT NOT NULL,
                        created_at TEXT NOT NULL
                    )
                """)
                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_panel_message(self, guild_id, channel_id, message_id, panel_type, created_at):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """
                    INSERT INTO panel_messages (guild_id, channel_id, message_id, panel_type, created_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (guild_id, channel_id, message_id, panel_type, created_at),
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Error in add_panel_message: {e}")
            raise

    def get_panel_message(self, message_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM panel_messages WHERE message_id = ?", (message_id,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_panel_message: {e}")
            raise

    def delete_panel_message(self, message_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM panel_messages WHERE message_id = ?", (message_id,))
                conn.commit()
        except Exception as e:
            print(f"Error in delete_panel_message: {e}")
            raise
