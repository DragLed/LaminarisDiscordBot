import sqlite3

class TicketRepository:
    def __init__(self):
        self.conn = sqlite3.connect("database.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            channel_id INTEGER,
            type TEXT,
            created_at TEXT
        )
        """)
        self.conn.commit()


    def add_ticket(self, user_id, channel_id, ticket_type, created_at):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tickets (user_id, channel_id, type, created_at) VALUES (?, ?, ?, ?)",
            (
                user_id,
                channel_id,
                ticket_type,
                created_at
            )
        )
        conn.commit()
        conn.close()

        return cursor.lastrowid

    def get_tickets(self):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets"
        )
        tickets = cursor.fetchall()
        conn.close()
        
        return tickets



    def get_ticket_by_channel(self, channel_id):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets WHERE channel_id = ?",
            (channel_id,)
        )

        ticket = cursor.fetchall()
        conn.close()
        
        return ticket


    def count_tickets(self):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM tickets"
        )
        count = cursor.fetchone()[0]
        conn.close()
        
        return count

    def get_ticket_by_channel_and_type(self, channel_id, ticket_type):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM tickets WHERE channel_id = ? AND type = ?",
            (channel_id, ticket_type)
        )

        ticket = cursor.fetchall()
        conn.close()
        
        return ticket

    def delete_ticket(self, channel_id):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM tickets WHERE channel_id = ?",
            (channel_id,)
        )
        conn.commit()
        conn.close()
