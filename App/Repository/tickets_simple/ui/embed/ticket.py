from discord import ui
import discord

from Repository.database.TicketRepository import TicketRepository

from config.ids import STAFF_ROLE as staff_role

TicketRepository = TicketRepository()


class TicketEmbed():
    @staticmethod
    async def send(interaction, channel, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.green())

        ticket_author = TicketRepository.get_author(ticket_id=ticket_id)    
        user_id = ticket_author[2] 
        user = interaction.guild.get_member(user_id)

        owner_role = interaction.guild.get_role(staff_role) 
        container.add_item(ui.TextDisplay(owner_role.mention))

        container.add_item(ui.TextDisplay("Здравствуйте, ожидайте ответа администрации."))

        container.add_item(ui.Separator())

        from Repository.tickets_simple.ui.button.index import ClaimTicketButton, CloseTicketButton, TakeToWorkTicketButton, TakeToWorkTicketButtonDisable
        
        row = ui.ActionRow()
        staff = TicketRepository.check_staff_in_ticket(ticket_id=ticket_id)  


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
