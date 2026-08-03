from discord import ui
import discord

from interface.createTextChannel import CreateTextChannel
from Repository.database.TicketRepository import TicketRepository
from datetime import datetime

TicketRepository = TicketRepository()

class TicketApplicationEmbed:
    @staticmethod
    async def build():
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(
            accent_color=discord.Colour.brand_green()
        )

        img = ui.MediaGallery()
        img.add_item(
            media="https://i.postimg.cc/50yChf0S/banner-personal.png"
        )

        container.add_item(img)

        container.add_item(ui.TextDisplay(
            "# 🛡️ Заявка в персонал\n\n"
            "Спасибо за интерес к **Laminaris**!\n\n"

            "Мы всегда рады новым людям, которые готовы **помогать игрокам**, "
            "**развивать проект** и становиться частью нашей команды."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 📋 Перед подачей заявки\n\n"

            "**Подготовьте следующую информацию:**\n\n"

            "• 👤 Немного о себе.\n"
            "• 💼 Ваш опыт (если имеется).\n"
            "• 💡 Причину вступления в команду.\n"
            "• 🤝 Готовность соблюдать правила проекта."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 📨 После отправки\n\n"

            "> 🔎 Заявка автоматически попадёт администрации.\n"
            "> 📑 Каждая анкета рассматривается индивидуально.\n"
            "> ⏳ Обычно проверка занимает **от нескольких часов до нескольких дней**.\n"
            "> 💬 При положительном решении мы обязательно свяжемся с вами."
        ))

        container.add_item(ui.Separator())

        container.add_item(ui.TextDisplay(
            "## 🚀 Всё готово?\n\n"

            "**Выберите интересующую должность** в меню ниже и "
            "**приступайте к заполнению анкеты.**"
        ))


        container.add_item(ui.TextDisplay(
            "-# 💚 Каждая большая история начинается с одного шага. Возможно, ваш начинается именно здесь."
        ))

        layout.add_item(container)
        
        return layout, StaffApplicationView()
        
    @staticmethod
    async def send(channel):
        layout = (await TicketApplicationEmbed.build())[0]
        message = await channel.send(view=layout)
        await channel.send(view=StaffApplicationView())
        return message
class StaffApplicationSelect(ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label="Дизайнер",
                value="designer",
                description="Создание баннеров, графика соцсетей, оформление Discord.",
                emoji="✏️"
            ),
            discord.SelectOption(
                label="Монтажёр и Контент-мейкер",
                value="content_creator",
                description="Создание коротких видеороликов для TikTok и YouTube.",
                emoji="🎬"
            ),
            discord.SelectOption(
                label="Хелпер",
                value="helper",
                description="Помощь игрокам в чате, контроль за соблюдением правил.",
                emoji="🛡️"
            ),
            discord.SelectOption(
                label="Технический специалист",
                value="tech_specialist",
                description="Настройка плагинов, техническая поддержка сервера.",
                emoji="⚙️"
            ),
        ]

        super().__init__(
            placeholder="💼 Выберите интересующую должность...",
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


        if value == "designer":
            ticket_type = "Заявка на Дизайнера"
        elif value == "content_creator":
            ticket_type ="Заявка на Контент Мейкера"
        elif value == "helper":
            ticket_type ="Заявка на Хелпера"
        elif value == "tech_specialist":
            ticket_type ="Заявка на Тех Специалиста"
        else:
            await interaction.response.send_message(
                "Неизвестный тип заявки.",
                ephemeral=True
            )
            return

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

        from ui.tickets_simple.embed.ticket import TicketEmbed
        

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