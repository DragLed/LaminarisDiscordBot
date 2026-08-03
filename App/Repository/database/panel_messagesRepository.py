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
                        panel_name TEXT PRIMARY KEY,
                        channel_id INTEGER NOT NULL,
                        message_id INTEGER NOT NULL
                    )
                """)
                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_panel_message(self, panel_name, channel_id, message_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    """
                    INSERT INTO panel_messages (panel_name, channel_id, message_id)
                    VALUES (?, ?, ?)
                    """,
                    (panel_name, channel_id, message_id),
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Error in add_panel_message: {e}")
            raise

    def get_panel_message_id(self, panel_name):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT message_id FROM panel_messages WHERE panel_name = ?", (panel_name,))
                return cursor.fetchone()
        except Exception as e:
            print(f"Error in get_panel_message_id: {e}")
            raise

    def delete_panel_message(self, panel_name):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM panel_messages WHERE panel_name = ?", (panel_name,))
                conn.commit()
        except Exception as e:
            print(f"Error in delete_panel_message: {e}")
            raise
