from discord import ui
import discord


class TicketEmbed():
    @staticmethod
    async def send(interaction, channel, ticket_type):
        layout = ui.LayoutView()
        container = ui.Container(accent_color=discord.Colour.green())

        container.add_item(ui.TextDisplay(f"# Заявка - {interaction.user.global_name}"))
        container.add_item(ui.Separator())

        # img = ui.MediaGallery()
        # img.add_item(media="https://media.discordapp.net/attachments/1523846284392271984/1531693504189829140/32bdcd07709d6f10.png?ex=6a6cc73c&is=6a6b75bc&hm=070d7a3134cf186a855ba472770f16eb94853bad12690cbf7fe16f59b9876a5a&=&format=webp&quality=lossless&width=2048&height=683")
        
        # container.add_item(img)

        container.add_item(ui.TextDisplay("Здравствуйте, ожидайте ответа администрации."))

        container.add_item(ui.Separator())

        from Repository.request_staff.ui.button.index import ClaimTicketButton, CloseTicketButton
        
        row = ui.ActionRow(
                    ClaimTicketButton(interaction.user, ticket_type),
                    CloseTicketButton(interaction.user, ticket_type)              
                )
        container.add_item(row)

        layout.add_item(container)
        
        await channel.send(view=layout)
