from discord import ui
import discord

from Repository.database.ticket_usersRepository import TicketUsersRepository

import os
from dotenv import load_dotenv


TicketUsersRepository = TicketUsersRepository()

load_dotenv()

staff_role = int(os.getenv("STAFF_ROLE"))


class TicketEmbed():
    @staticmethod
    async def send(interaction, channel, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.brand_green())


        owner_role = interaction.guild.get_role(staff_role) 
        container.add_item(ui.TextDisplay(owner_role.mention))

        container.add_item(ui.TextDisplay("Здравствуйте, ожидайте ответа администрации."))

        container.add_item(ui.Separator())

        from ui.tickets_simple.button.index import ClaimTicketButton, CloseTicketButton, TakeToWorkTicketButton, TakeToWorkTicketButtonDisable
        
        row = ui.ActionRow()
        staff = TicketUsersRepository.check_staff_in_ticket(ticket_id=ticket_id)  


        if not staff:
            
            row.add_item(TakeToWorkTicketButton(ticket_id))  
             
        else:
            member = interaction.guild.get_member(staff)
            row.add_item(
                ClaimTicketButton(ticket_id))
            row.add_item(CloseTicketButton(ticket_id))
            row.add_item(TakeToWorkTicketButtonDisable(member.global_name))
        container.add_item(row)

        layout.add_item(container)
        
        await channel.send(view=layout)
