import discord
from discord import ui
from datetime import datetime

from Repository.database.ticketsRepository import TicketsRepository
from Repository.database.ticket_answersRepository import TicketAnswersRepository
from Repository.database.ticket_usersRepository import TicketUsersRepository

import os
from dotenv import load_dotenv

load_dotenv()

LOGS = int(os.getenv("LOG_CHANNEL_COURT"))

TicketsRepository = TicketsRepository()
TicketAnswersRepository = TicketAnswersRepository()
TicketUsersRepository = TicketUsersRepository()

class LogsEmbed():
    async def send(interaction, ticket_id):

        _, guild_id, channel_id, author_id, ticket_type, status, created_at, closed_at, closed_by   = TicketsRepository.get_ticket(ticket_id)
        answers = TicketAnswersRepository.get_answers(ticket_id)
        staff_member_id = TicketUsersRepository.check_staff_in_ticket(ticket_id)

        layout = ui.LayoutView(timeout=None)

        container = ui.Container()
        if status == "Принят":
            container.accent_color = discord.Colour.green()
        else:
            container.accent_color = discord.Colour.red()

        container.add_item(ui.TextDisplay(f"# 📋 Лог тикета #{ticket_id}"))

        container.add_item(ui.Separator())
        author = interaction.guild.get_member(author_id)
        created_timestamp = datetime.strptime(created_at, "%Y-%m-%d %H:%M:%S").timestamp()

        container.add_item(ui.TextDisplay(
            f"### 👤 Основная информация\n"
            f"**Автор:** {author.mention}\n"
            f"**Тип:** {ticket_type}\n"
            f"**Дата открытия:** <t:{int(created_timestamp)}:F>\n"
            f"**Статус:** {'🟢 Принят' if status == 'Принят' else '🔴 Отклонён'}"
        ))

        container.add_item(ui.Separator())
        closed_timestamp = datetime.strptime(closed_at, "%Y-%m-%d %H:%M:%S").timestamp()
        container.add_item(ui.TextDisplay(
            f"### 🛠️ Обработка\n"
            f"**Закрыл:** {interaction.user.mention}\n"
            f"**Дата закрытия:** <t:{int(closed_timestamp)}:F>\n"
            f"**ID тикета:** `{ticket_id}`"
        ))
        container.add_item(ui.Separator())
        staff_member = interaction.guild.get_member(staff_member_id)
        container.add_item(ui.TextDisplay(
            f"### 👮 Ответственный\n"
            f"{staff_member.mention}\n"
            f""
        ))

        if answers:
            container.add_item(ui.Separator())
            
            container.add_item(ui.TextDisplay("## 📝 Ответы пользователя"))
            for _, _, question, answer in answers:
                container.add_item(
                    ui.TextDisplay(
                        f"### {question}\n"
                        f">>> {answer}"
                    )
                )
                container.add_item(ui.Separator())

        layout.add_item(container)
        await interaction.channel.delete()
        channel = interaction.guild.get_channel(LOGS)
        await channel.send(view=layout)

