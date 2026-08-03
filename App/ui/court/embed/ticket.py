from discord import ui
import discord

from Repository.database.ticketsRepository import TicketsRepository
from Repository.database.ticket_answersRepository import TicketAnswersRepository
from Repository.database.ticket_usersRepository import TicketUsersRepository

import os
from dotenv import load_dotenv

load_dotenv()

staff_role = int(os.getenv("STAFF_ROLE"))

TicketsRepository = TicketsRepository()
TicketAnswersRepository = TicketAnswersRepository()
TicketUsersRepository = TicketUsersRepository()


class TicketEmbed():

    
    @staticmethod
    async def send(interaction, channel, ticket_id):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.brand_green())

        response = TicketAnswersRepository.get_answers(ticket_id)
        owner_role = interaction.guild.get_role(staff_role)

        if owner_role:
            container.add_item(ui.TextDisplay(owner_role.mention))

        ticket_author = TicketUsersRepository.get_author(ticket_id=ticket_id)

        user_id = ticket_author[2]
        user = interaction.guild.get_member(user_id)

        answers = {}
        for item in response:
            answers[item[2]] = item[3]

        # Баннер
        img = ui.MediaGallery()
        img.add_item(
            media="https://wertigo.ru/api/shared_files/378199f9-c8af-4f80-9efa-1bab6e7531cf/files/378199f9-c8af-4f80-9efa-1bab6e7531cf/preview"
        )
        container.add_item(img)

        container.add_item(ui.Separator())

        container.add_item(
            ui.TextDisplay(
                "# ⚖️ Судебное обращение\n"
                "Ваше обращение успешно зарегистрировано и передано на рассмотрение судебной администрации."
            )
        )

        container.add_item(ui.Separator())

        container.add_item(
            ui.TextDisplay(
                f"👤 **Истец:** {user.mention}\n"
                f"🆔 **ID пользователя:** `{user_id}`\n"
                f"📂 **Номер дела:** `#{ticket_id}`"
            )
        )

        container.add_item(ui.Separator())
        # conflict_users = TicketUsersRepository.get_conflict_users(ticket_id=ticket_id)

        # if conflict_users:
        #     if len(conflict_users) > 1:
        #         text = "### 👥 Отчетчики\n"
        #     else:
        #         text = "### 👥 Отчетчик\n"

        #     for conflict_user in conflict_users:
        #         user_id = conflict_user[2]  # если user_id находится в третьем столбце
        #         member = interaction.guild.get_member(user_id)

        #         if member:
        #             text += f"• {member.mention}\n"
        #         else:
        #             text += f"• <@{user_id}> (`{user_id}`)\n"

        #     container.add_item(ui.TextDisplay(text))
        # else:
        #     container.add_item(
        #         ui.TextDisplay(
        #             "### 👥 Отчетчик(-и)\n"
        #             "-# Не добавлены."
        #         )
        #     )

        # container.add_item(ui.Separator())

        # Ответы пользователя
        for question, answer in answers.items():
            container.add_item(
                ui.TextDisplay(
                    f"### {question}\n"
                    f"{answer}"
                )
            )
            container.add_item(ui.Separator())

        # Кто рассматривает дело
        staff = TicketUsersRepository.check_staff_in_ticket(ticket_id=ticket_id)

        from ui.court.button.index import (
                    EditTicketButton,
                    ClaimTicketButton,
                    CloseTicketButton,
                    TakeToWorkTicketButton,
                    TakeToWorkTicketButtonDisable,
                )
        
        if not staff:
            section2=ui.Section(
                        accessory=TakeToWorkTicketButton(ticket_id)
                    )
            section2.add_item(
                ui.TextDisplay(
                    "### ⏳ Статус дела\n"
                    "Ожидает назначения судебного администратора."
                )
            )
        else:
            member = interaction.guild.get_member(staff)

            section2=ui.Section(accessory=TakeToWorkTicketButtonDisable(member.global_name if member else "Неизвестно"))

            if member:
                section2.add_item(
                    ui.TextDisplay(
                        f"### 👨‍⚖️ Статус дела\n"
                        f"Дело находится на рассмотрении {member.mention}."
                    )
                )
            else:
                section2.add_item(
                    ui.TextDisplay(
                        "### 👨‍⚖️ Статус дела\n"
                        "Дело уже назначено судебному администратору."
                    )
                )
        container.add_item(section2)
        container.add_item(ui.Separator())

        container.add_item(
            ui.TextDisplay(
                "### 📋 Что будет дальше?\n"
                "• Судебная администрация изучит материалы дела.\n"
                "• При необходимости у сторон могут запросить дополнительные доказательства.\n"
                "• После рассмотрения будет вынесено окончательное решение.\n"
                "• Все участники дела будут уведомлены о решении."
            )
        )

        container.add_item(ui.Separator())

        

        row = ui.ActionRow(EditTicketButton(ticket_id))

        
        if staff:
            row.add_item(ClaimTicketButton(ticket_id))

            row.add_item(CloseTicketButton(ticket_id))

        container.add_item(row)

        layout.add_item(container)

        await channel.send(view=layout)
        # if not conflict_users:
        #     await channel.send(
        #         "### 👥 Выберите участников конфликта\n"
        #         "-# Можно выбрать до 5 человек. ТОЛЬКО 1 раз! После выбора участников конфликта, их нельзя будет изменить.\n",
        #         view=AddConflictUserView(ticket_id, channel)
        #     )

# class AddConflictUserSelect(ui.UserSelect):
#     def __init__(self, ticket_id: int, channel: discord.TextChannel):
#         super().__init__(
#             placeholder="Выберите участников конфликта (до 5 человек)",
#             min_values=1,
#             max_values=5,
#         )
#         self.ticket_id = ticket_id
#         self.channel = channel

#     async def callback(self, interaction: discord.Interaction):
#         for member in self.values:
#             TicketUsersRepository.add_user(
#                 ticket_id=self.ticket_id,
#                 user_id=member.id,
#                 role="conflict",
#                 joined_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#             )
#             await self.channel.set_permissions(
#                         member,
#                         view_channel=True,
#                         send_messages=True
#                     )

#         await interaction.response.send_message(
#             f"✅ Добавлено участников: **{len(self.values)}**",
#             ephemeral=True
#         )
#         await interaction.channel.purge(limit=50)
#         await TicketEmbed().send(interaction, self.channel, self.ticket_id)

# class AddConflictUserView(ui.View):
#     def __init__(self, ticket_id: int, channel: discord.TextChannel):
#         super().__init__(timeout=None)

#         self.ticket_id = ticket_id
#         self.channel = channel
#         self.add_item(AddConflictUserSelect(ticket_id, channel))