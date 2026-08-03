import sqlite3
from contextlib import closing


class TicketRepository:
    def __init__(self):
        try:
            self.create_table()
        except Exception as e:
            print(f"Error in __init__: {e}")
            raise

    def create_table(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                # Основная таблица тикетов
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

                # Пользователи, относящиеся к тикету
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

                # Ответы на вопросы анкеты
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

                # Сообщения в каналах (applications)
                cursor.execute("""
                    CREATE TABLE panel_messages (
                        panel_name TEXT PRIMARY KEY,
                        channel_id INTEGER NOT NULL,
                        message_id INTEGER NOT NULL
                    )
                """)

                conn.commit()
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise

    def add_ticket(self, guild_id, channel_id, author_id, ticket_type, status, created_at):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "INSERT INTO tickets (guild_id, channel_id, author_id, type, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        guild_id,
                        channel_id,
                        author_id,
                        ticket_type,
                        status,
                        created_at
                    )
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
                cursor.execute(
                    "SELECT * FROM tickets WHERE id = ?",
                    (id,)
                )
                ticket = cursor.fetchone()
                if ticket:
                    cursor.execute("""
                    UPDATE tickets
                    SET closed_at = ?, closed_by = ?, status = ?
                    WHERE id = ?
                    """,
                    (
                        closed_at,
                        closed_by,
                        status,
                        id
                    ))
                    conn.commit()

                    return True

                return False
        except Exception as e:
            print(f"Error in close_ticket: {e}")
            raise

    def get_tickets(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM tickets"
                )
                tickets = cursor.fetchall()

                return tickets
        except Exception as e:
            print(f"Error in get_tickets: {e}")
            raise

    def get_ticket_by_channel(self, channel_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM tickets WHERE channel_id = ?",
                    (channel_id,)
                )

                ticket = cursor.fetchone()

                return ticket
        except Exception as e:
            print(f"Error in get_ticket_by_channel: {e}")
            raise

    def count_tickets(self):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT COUNT(*) FROM tickets"
                )
                count = cursor.fetchone()[0]

                return count
        except Exception as e:
            print(f"Error in count_tickets: {e}")
            raise

    def delete_ticket(self, id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "DELETE FROM tickets WHERE id = ?",
                    (id,)
                )
                conn.commit()
        except Exception as e:
            print(f"Error in delete_ticket: {e}")
            raise

    def add_user(self, ticket_id, user_id, role, joined_at):
        with sqlite3.connect("database.db") as conn:
            # Включаем поддержку внешних ключей
            conn.execute("PRAGMA foreign_keys = ON")
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO ticket_users (ticket_id, user_id, role, joined_at)
                VALUES (?, ?, ?, ?)
                """,
                (
                    ticket_id,
                    user_id,
                    role,
                    joined_at,
                ),
            )

            conn.commit()
            return cursor.lastrowid

    def check_staff_in_ticket(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM ticket_users WHERE ticket_id = ? AND role = ?",
                    (ticket_id, "staff")
                )
                respone = cursor.fetchone()
                if respone:
                    return respone[2]
                return respone
        except Exception as e:
            print(f"Error in check_staff_in_ticket: {e}")
            raise

    def add_answers(self, ticket_id, question_text, answer):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "INSERT INTO ticket_answers (ticket_id, question_text, answer) VALUES (?, ?, ?)",
                    (
                        ticket_id,
                        question_text,
                        answer
                    )
                )
                conn.commit()

                return cursor.lastrowid
        except Exception as e:
            print(f"Error in add_answers: {e}")
            raise

    def delete_all_answers(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute(
                    "DELETE FROM ticket_answers WHERE ticket_id = ?",
                    (ticket_id,)
                )

                conn.commit()
        except Exception as e:
            print(f"Error in delete_all_answers: {e}")
            raise

    def get_answer(self, ticket_id, question_text):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                # Включаем поддержку внешних ключей
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()

                cursor.execute("SELECT * FROM ticket_answers WHERE ticket_id =  ? AND question_text = ?",
                               (ticket_id, question_text))
                row = cursor.fetchone()

                return row[-1] if row else None
        except Exception as e:
            print(f"Error in get_answer: {e}")
            raise

    def get_ticket(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    "SELECT * FROM tickets WHERE id = ?",
                    (ticket_id,)
                )

                ticket = cursor.fetchone()

                return ticket
        except Exception as e:
            print(f"Error in get_ticket: {e}")
            raise

    def get_users(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ?
                    """,
                    (ticket_id,)
                )

                users = cursor.fetchall()

                return users
        except Exception as e:
            print(f"Error in get_users: {e}")
            raise

    def get_author(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ? AND role = 'author'
                    """,
                    (ticket_id,)
                )

                users = cursor.fetchone()

                return users
        except Exception as e:
            print(f"Error in get_author: {e}")
            raise

    def get_conflict_users(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT *
                    FROM ticket_users
                    WHERE ticket_id = ? AND role = 'conflict'
                    """,
                    (ticket_id,)
                )

                users = cursor.fetchone()

                return users
        except Exception as e:
            print(f"Error in get_conflict_users: {e}")
            raise
        
    def get_answers(self, ticket_id):
        try:
            with closing(sqlite3.connect("database.db")) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT *
                    FROM ticket_answers
                    WHERE ticket_id = ?
                    """,
                    (ticket_id,)
                )

                answers = cursor.fetchall()

                return answers
        except Exception as e:
            print(f"Error in get_answers: {e}")
            raise


    def get_panel_message_id(self, panel_name):
            try:
                with closing(sqlite3.connect("database.db")) as conn:
                    cursor = conn.cursor()
    
                    cursor.execute(
                        """
                        SELECT *
                        FROM panel_messages
                        WHERE panel_name = ?
                        """,
                        (panel_name,)
                    )
    
                    response = cursor.fetchone()
    
                    return response
            except Exception as e:
                print(f"Error in get_panel_message_id: {e}")
                raise
    
    def add_panel_message_id(self, panel_name, channel_id, message_id):
            try:
                with closing(sqlite3.connect("database.db")) as conn:
                    # Включаем поддержку внешних ключей
                    conn.execute("PRAGMA foreign_keys = ON")
                    cursor = conn.cursor()
    
                    cursor.execute(
                        "INSERT INTO panel_messages (panel_name, channel_id, message_id) VALUES (?, ?, ?)",
                        (
                            panel_name,
                            channel_id,
                            message_id
                        )
                    )
                    conn.commit()
    
                    return cursor.lastrowid
            except Exception as e:
                print(f"Error in add_panel_message_id: {e}")
                raise