import sqlite3
from contextlib import closing


class TicketAnswersRepository:
    def create_table(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS ticket_answers (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        ticket_id INTEGER NOT NULL,
                        question_text TEXT NOT NULL,
                        answer TEXT NOT NULL,

                        FOREIGN KEY (ticket_id)
                            REFERENCES tickets(id)
                            ON DELETE CASCADE
                    )
                """)
                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_answers(self, ticket_id, question_text, answer):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO ticket_answers (ticket_id, question_text, answer) VALUES (?, ?, ?)",
                    (ticket_id, question_text, answer),
                )
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            print(f"Error in add_answers: {e}")
            raise

    def delete_all_answers(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM ticket_answers WHERE ticket_id = ?", (ticket_id,))
                conn.commit()
        except Exception as e:
            print(f"Error in delete_all_answers: {e}")
            raise

    def get_answer(self, ticket_id, question_text):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT * FROM ticket_answers WHERE ticket_id =  ? AND question_text = ?",
                    (ticket_id, question_text),
                )
                row = cursor.fetchone()
                return row[-1] if row else None
        except Exception as e:
            print(f"Error in get_answer: {e}")
            raise

    def get_answers(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT *
                    FROM ticket_answers
                    WHERE ticket_id = ?
                    """, (ticket_id,))
                return cursor.fetchall()
        except Exception as e:
            print(f"Error in get_answers: {e}")
            raise
