from discord import ui
import discord

from Repository.database.TicketRepository import TicketRepository

TicketRepository = TicketRepository()

class TicketLSEmbed():
    @staticmethod
    async def send(interaction, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.green())

        ticket_author = TicketRepository.get_author(ticket_id=ticket_id)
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
        img.add_item(media="https://media.discordapp.net/attachments/1531480602384273420/1531642208560742500/ChatGPT_Image_28_._2026_._15_39_06.png?ex=6a69f477&is=6a68a2f7&hm=1b55940a88431fb741ffd02a0f5f691655bd132ad5273c47557f636693c9906e&=&format=webp&quality=lossless&width=1872&height=657")
        
        container.add_item(img)

        layout.add_item(container)
        
        await user.send(view=layout)
