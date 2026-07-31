from discord import ui
import discord
from datetime import datetime

class LogsEmbed():
    async def send(interaction, channel, owner, status, ticket_type):
        layout = ui.LayoutView()

        container = ui.Container()

        container.add_item(ui.TextDisplay(f"## 📋 **Лог**-{interaction.channel.name}")) 
        container.add_item(ui.Separator())
        container.add_item(ui.TextDisplay(f"🎫 ** Открыл тикет: ** {owner.mention} \n\n"))

        if status == "Отклонён":
            container.accent_color=discord.Colour.red()

            container.add_item(ui.TextDisplay("📌 ** Статус тикета: ** Отклонён ❌ \n\n"))


        elif status == "Принят":
            container.accent_color=discord.Colour.green()
            container.add_item(ui.TextDisplay("📌 ** Статус тикета: ** Принят ✅\n\n"))

        container.add_item(ui.TextDisplay(f"🎯 ** Цель тикета: ** {ticket_type} \n\n"))
        container.add_item(ui.TextDisplay(f"🕒 ** Закрыт: ** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} \n\n"))
        container.add_item(ui.TextDisplay(f"🔒 ** Закрыл: ** {interaction.user.mention} \n\n"))

        layout.add_item(container)
        await interaction.channel.delete()
        await channel.send(view=layout)

