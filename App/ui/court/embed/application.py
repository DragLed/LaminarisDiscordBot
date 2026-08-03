from discord import ui
import discord


class TicketApplicationEmbed():
    @staticmethod
    async def build():
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.brand_green())

        img = ui.MediaGallery()
        img.add_item(media="https://i.postimg.cc/jSPGk1Ly/banner-sud.png")

        container.add_item(img)
        container.add_item(ui.Separator())
        

        from ui.court.button.index import CreateTicketButton

        section1 = ui.Section(
            accessory=CreateTicketButton()
            )
        section1.add_item(ui.TextDisplay(
                    "# ⚖️ Суд «Laminaris»\n"
                    "Сложные конфликты: ник нарушителя, что произошло и ваше требование."
                ))
        container.add_item(section1)
        container.add_item(ui.TextDisplay("-# 📜 Все обращения рассматриваются администрацией в порядке очереди."))

        layout.add_item(container)

        return layout
    
    @staticmethod
    async def send(channel):
        return await channel.send(view=await TicketApplicationEmbed.build())
