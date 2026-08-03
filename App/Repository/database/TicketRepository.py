import sqlite3

class TicketRepository:
    def __init__(self):
        
        self.create_table()

    def create_table(self):
        conn = sqlite3.connect("database.db")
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

        conn.commit()
        conn.close()


    def add_ticket(self, guild_id, channel_id, author_id, ticket_type, status, created_at):
        conn = sqlite3.connect("database.db")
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
        conn.close()

        return cursor.lastrowid

    def close_ticket(self, id, closed_at, closed_by,status):
        conn = sqlite3.connect("database.db")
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
            conn.close()

            return True
            
        else:
            conn.close()
            return False
        


    def get_tickets(self):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets"
        )
        tickets = cursor.fetchall()
        conn.close()
        
        return tickets



    def get_ticket_by_channel(self, channel_id):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets WHERE channel_id = ?",
            (channel_id,)
        )

        ticket = cursor.fetchone()
        conn.close()
        
        return ticket


    def count_tickets(self):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM tickets"
        )
        count = cursor.fetchone()[0]
        conn.close()
        
        return count


    def delete_ticket(self, id):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM tickets WHERE id = ?",
            (id,)
        )
        conn.commit()
        conn.close()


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
        conn = sqlite3.connect("database.db")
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
        conn.close()
        return respone
        

        

    def add_answers(self, ticket_id, question_text, answer):
        conn = sqlite3.connect("database.db")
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
        conn.close()
    
        return cursor.lastrowid

    def delete_all_answers(self, ticket_id):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM ticket_answers WHERE ticket_id = ?",
            (ticket_id,)
        )

        conn.commit()
        conn.close()


    def get_answer(self, ticket_id, question_text):
        conn = sqlite3.connect("database.db")
        # Включаем поддержку внешних ключей
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM ticket_answers WHERE ticket_id =  ? AND question_text = ?",
                       (ticket_id, question_text))
        row = cursor.fetchone()
        conn.close()

        return row[-1] if row else None


    def get_ticket(self, ticket_id):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        )

        ticket = cursor.fetchone()
        conn.close()

        return ticket

    def get_users(self, ticket_id):
        conn = sqlite3.connect("database.db")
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
        conn.close()

        return users

    def get_author(self, ticket_id):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM ticket_users
            WHERE ticket_id = ? AND role = 'author'
            """,
            (ticket_id,)
        )

        user = cursor.fetchone()
        conn.close()

        return user

    def get_conflict_users(self, ticket_id):
            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()
    
            cursor.execute(
                """
                SELECT *
                FROM ticket_users
                WHERE ticket_id = ? AND role = 'conflict'
                """,
                (ticket_id,)
            )
    
            users = cursor.fetchall()
            conn.close()
    
            return users

    def get_answers(self, ticket_id):
        conn = sqlite3.connect("database.db")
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
        conn.close()

        return answers