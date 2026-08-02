from discord import ui
import discord

from interface.createTextChannel import CreateTextChannel
from Repository.database.TicketRepository import TicketRepository
from datetime import datetime

TicketRepository = TicketRepository()

class TicketApplicationEmbed:
    @staticmethod
    async def send(channel):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(
            accent_color=discord.Colour.green()
        )

        img = ui.MediaGallery()
        img.add_item(
            media="https://media.discordapp.net/attachments/1531374305303334962/1532613849520537620/ChatGPT_Image_31_._2026_._07_59_50.png?ex=6a6d7d60&is=6a6c2be0&hm=8b9f2bd1d2b0cc75993226c1360f79dff6aae18cf6e03ba76b8f1d8368c67061&=&format=webp&quality=lossless&width=512&height=192"
        )

        container.add_item(img)

        container.add_item(ui.TextDisplay(
            "# 👥 Поддержка\n\n"

            "**Все вопросы и проблемы на нашем сервере решаются через**\n"
            "**централизованную систему тикетов.** Это гарантирует порядок\n"
            "и оперативность решения любых ситуаций."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## ❓ Когда создавать тикет\n\n"

            "> • Техническая поддержка\n"
            "> • Вопросы по игровому процессу\n"
            "> • Жалобы на игроков или персонал\n"
            "> • Сообщение об ошибках\n"
            "> • Предложения по улучшению сервера\n"
            "> • Любые другие вопросы"
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 🔍 Перед открытием тикета\n\n"

            "Рекомендуем сначала ознакомиться с каналом https://discord.com/channels/1486895739580846092/1486895740595732483 .\n"
            "Возможно, ответ на ваш вопрос уже находится там."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 📌 Важно\n\n"

            "• Один вопрос — один тикет.\n"
            "• Подробно опишите ситуацию.\n"
            "• Не упоминайте персонал без необходимости.\n"
            "• Не создавайте несколько тикетов одновременно.\n"
            "• Дождитесь ответа администрации."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 🎫 Создание обращения\n\n"

            "**Выберите категорию обращения** в меню ниже.\n"
            "После выбора автоматически создастся приватный канал,\n"
            "где вы сможете подробно описать свою проблему."
        ))

        container.add_item(ui.TextDisplay(
            "-# 💚 Спасибо, что помогаете делать Laminaris лучше!"
        ))

        layout.add_item(container)

        await channel.send(view=layout)
        await channel.send(view=StaffApplicationView())


class StaffApplicationSelect(ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Жалоба на стафф",
                value="staff_report",
                description="Сообщить о нарушении со стороны персонала.",
                emoji="🚨"
            ),
            discord.SelectOption(
                label="Жалоба на игрока",
                value="player_report",
                description="Сообщить о нарушении правил игроком.",
                emoji="👤"
            ),
            discord.SelectOption(
                label="Задать вопрос",
                value="question",
                description="Получить помощь или ответ на вопрос.",
                emoji="❓"
            ),
            discord.SelectOption(
                label="Сообщить о баге",
                value="bug_report",
                description="Нашли ошибку? Сообщите нам.",
                emoji="🪲"
            ),
            discord.SelectOption(
                label="Другое",
                value="other",
                description="Любые другие обращения.",
                emoji="💬"
            ),
        ]

        super().__init__(
            placeholder="🎫 Выберите категорию обращения...",
            min_values=1,
            max_values=1,
            options=options,
            custom_id="staff_application_select"
        )

    async def callback(self, interaction: discord.Interaction):
        value = self.values[0]

        await interaction.response.send_message(
                            "Laminaris Bot рабоатает ...", ephemeral=True
                        )

        number = TicketRepository.count_tickets()
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


        if value == "staff_report":
            ticket_type = "Жалоба на стафф"

        elif value == "player_report":
            ticket_type = "Жалоба на игрока"

        elif value == "question":
            ticket_type = "Вопрос"

        elif value == "bug_report":
            ticket_type = "Сообщение о баге"

        elif value == "other":
            ticket_type = "Другое обращение"

        nameTextChannel =f"Тикет-{ticket_type}-{(number + 1):04d}"
        channel = await CreateTextChannel(nameTextChannel, interaction)

        ticket_id = TicketRepository.add_ticket(
                                    guild_id=interaction.guild.id,
                                    channel_id=channel.id,
                                    author_id=interaction.user.id, 
                                    ticket_type=ticket_type,
                                    status="Открыт",
                                    created_at=created_at
                                )

        from Repository.tickets_simple.ui.embed.ticket import TicketEmbed
        

        member = interaction.user
        await channel.set_permissions(
                    member,
                    view_channel=True,
                    send_messages=True
                )
        TicketRepository.add_user(
                    ticket_id=ticket_id, 
                    user_id=interaction.user.id, 
                    role="author",
                    joined_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    ) 
        await TicketEmbed().send(interaction, channel, ticket_id)
        await interaction.edit_original_response(
                    content=f"Тикет создан! {channel.mention}"
                    )   


class StaffApplicationView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

        self.add_item(StaffApplicationSelect())