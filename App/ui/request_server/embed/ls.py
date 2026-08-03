from discord import ui
import discord

from Repository.database.ticket_usersRepository import TicketUsersRepository

TicketUsersRepository = TicketUsersRepository()

class TicketLSEmbed():
    @staticmethod
    async def send(interaction, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.dark_green())

        ticket_author = TicketUsersRepository.get_author(ticket_id=ticket_id)
        user_id = ticket_author[2]
        user = interaction.guild.get_member(user_id)

        container.add_item(ui.TextDisplay(f"# {user.mention} Поздравляем! Ваша заявка была принята."))
        container.add_item(ui.TextDisplay(
            "Для конформтной игры на сервере, пожалуйста, ознакомьтесь с https://discord.com/channels/1486895739580846092/1486895740595732483 если "
            "у вас возникнут вопросы, не стесняйтесь обращаться в https://discord.com/channels/1486895739580846092/1486895740595732486."
            ))
        container.add_item(ui.Separator())
        container.add_item(ui.TextDisplay("# Версия сервера:"))
        container.add_item(ui.TextDisplay("``` 1.21.11 ```"))
        container.add_item(ui.TextDisplay("# IP сервера:"))
        container.add_item(ui.TextDisplay("``` laminaris.leha.pw ```"))
        container.add_item(ui.TextDisplay("-# Java edition"))

        img = ui.MediaGallery()
        img.add_item(media="https://i.postimg.cc/X7CvBpmp/banner-prinat.png")
        
        container.add_item(img)

        layout.add_item(container)
        
        await user.send(view=layout)
