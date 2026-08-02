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
        respone = TicketRepository.get_answers(
            ticket_id
        )
        owner_role = interaction.guild.get_role(staff_role) 
        container.add_item(ui.TextDisplay(owner_role.mention))
        ticket_author = TicketRepository.get_author(ticket_id=ticket_id)
        
        user_id = ticket_author[2] 
        user = interaction.guild.get_member(user_id)
        answers = {}
            
        for item in respone:
            answers[item[2]] = item[3]

        img = ui.MediaGallery()
        img.add_item(media="https://media.discordapp.net/attachments/1523846284392271984/1531693504189829140/32bdcd07709d6f10.png?ex=6a6cc73c&is=6a6b75bc&hm=070d7a3134cf186a855ba472770f16eb94853bad12690cbf7fe16f59b9876a5a&=&format=webp&quality=lossless&width=2048&height=683")
        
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
        from Repository.request_server.ui.button.index import EditTicketButton, ClaimTicketButton, CloseTicketButton, TakeToWorkTicketButton, TakeToWorkTicketButtonDisable

        
        staff = TicketRepository.check_staff_in_ticket(ticket_id=ticket_id)  
        
        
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
