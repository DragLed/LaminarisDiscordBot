from discord import ui
import discord

from Repository.database.ticketsRepository import TicketsRepository
from Repository.database.ticket_answersRepository import TicketAnswersRepository
from Repository.database.ticket_usersRepository import TicketUsersRepository
import os
from dotenv import load_dotenv

TicketsRepository = TicketsRepository()
TicketAnswersRepository = TicketAnswersRepository()
TicketUsersRepository = TicketUsersRepository()

load_dotenv()

staff_role = int(os.getenv("STAFF_ROLE"))
class TicketEmbed():

    
    @staticmethod
    async def send(interaction, channel, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.brand_green())
        respone = TicketAnswersRepository.get_answers(
            ticket_id
        )
        owner_role = interaction.guild.get_role(staff_role) 
        container.add_item(ui.TextDisplay(owner_role.mention))
        ticket_author = TicketUsersRepository.get_author(ticket_id=ticket_id)
        
        user_id = ticket_author[2] 
        user = interaction.guild.get_member(user_id)
        answers = {}
            
        for item in respone:
            answers[item[2]] = item[3]

        img = ui.MediaGallery()
        img.add_item(media="https://i.postimg.cc/yYdFMXDw/banner-zaavkau.png")
        
        container.add_item(img)

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay("Здравствуйте, ожидайте ответа администрации."))

        container.add_item(ui.Separator())

        

        container.add_item(ui.TextDisplay(
            f"Пользователь: {user.mention}\n"
            f"ID: {user_id}\n"
            f"Номер тикета: #{ticket_id}\n\n"))
        container.add_item(ui.Separator())
        for answer in answers:
            container.add_item(ui.TextDisplay(f"** {answer} **"))
            container.add_item(ui.TextDisplay(answers[answer]))
            container.add_item(ui.Separator())
        from ui.request_server.button.index import EditTicketButton, ClaimTicketButton, CloseTicketButton, TakeToWorkTicketButton, TakeToWorkTicketButtonDisable

        
        staff = TicketUsersRepository.check_staff_in_ticket(ticket_id=ticket_id)  
        
        
        row = ui.ActionRow(EditTicketButton(ticket_id))

        if not staff:
            row.add_item(TakeToWorkTicketButton(ticket_id))   
        else:
            member = interaction.guild.get_member(staff)
            row.add_item(TakeToWorkTicketButtonDisable(member.global_name))
            row.add_item(ClaimTicketButton(user, answers["Ваш игровой никнейм"], ticket_id))
            row.add_item(CloseTicketButton(user, ticket_id))
        
        container.add_item(row)

        layout.add_item(container)
        
        await channel.send(view=layout)
