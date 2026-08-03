from Repository.database.panel_messagesRepository import PanelMessagesRepository
from Repository.database.ticket_answersRepository import TicketAnswersRepository
from Repository.database.ticket_usersRepository import TicketUsersRepository
from Repository.database.ticketsRepository import TicketsRepository


class TicketRepository(
    TicketsRepository,
    TicketUsersRepository,
    TicketAnswersRepository,
    PanelMessagesRepository,
):
    def __init__(self):
        try:
            self.create_tables()
        except Exception as e:
            print(f"Error in __init__: {e}")
            raise

    def create_tables(self):
        try:
            TicketsRepository.create_table(self)
            TicketUsersRepository.create_table(self)
            TicketAnswersRepository.create_table(self)
            PanelMessagesRepository.create_table(self)
        except Exception as e:
            print(f"Error in create_table: {e}")
            raise
