import discord
from discord import ui
from Repository.database.TicketRepository import TicketRepository
from interface.createTextChannel import CreateTextChannel
from datetime import datetime

from Repository.request_server.ui.embed.ticket import TicketEmbed

TicketRepository = TicketRepository()


class TicketModal(ui.Modal):
    def __init__(self):
        super().__init__(title="Заполните анкету",timeout=None)

        self.question = {
            "1": {
                "id": "Ваш игровой никнейм",
                "label": "Ваш игровой никнейм",
                "placeholder": "Введите ваш никнейм...",
                "style": discord.TextStyle.short,
                "required": True,
                "max_length": 27,
                "min_length": 3
            },
            "2": {
                "id": "Ваш возраст",
                "label": "Ваш возраст",
                "placeholder": "Введите ваш возраст...",
                "style": discord.TextStyle.short,
                "required": True,
                "max_length": 2,
                "min_length": 2
            },
            "3": {
                "id": "Откуда узнали о проекте?",
                "label": "Откуда узнали о проекте?",
                "placeholder": "Введите ваш ответ...",
                "style": discord.TextStyle.paragraph,
                "required": False,
                "max_length": 100,
                "min_length": 0
            },
            "4": {
                "id": "О себе",
                "label": "О себе",
                "placeholder": "Введите ваш ответ...",
                "style": discord.TextStyle.paragraph,
                "required": True,
                "max_length": 1000,
                "min_length": 100
            },
        }
        len_question=len(self.question)
        for i in range(1, len_question+1):
            text_input = ui.TextInput(
                label=self.question[str(i)]["label"],
                placeholder=self.question[str(i)]["placeholder"],
                style=self.question[str(i)]["style"],
                required=self.question[str(i)]["required"],
                max_length=self.question[str(i)]["max_length"],
                min_length=self.question[str(i)]["min_length"],
                custom_id=self.question[str(i)]["id"],
            )

            self.add_item(text_input)


    async def on_submit(self, interaction: discord.Interaction):

        await interaction.response.send_message(
                    "Laminaris Bot рабоатает ...", ephemeral=True
                )

        

        number = TicketRepository.count_tickets()

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        nameTextChannel =f"Тикет-{"Заявка на сервер"}-{(number + 1):04d}"
        channel = await CreateTextChannel(nameTextChannel,interaction)

        ticket_id = TicketRepository.add_ticket(
                    guild_id = interaction.guild.id,
                    channel_id=channel.id,
                    author_id=interaction.user.id,
                    ticket_type="Заявка на сервер",
                    status="Открыт",
                    created_at=created_at
                )

        answers = {}
        
        for item in self.children:
            answers[item.custom_id] = item.value
            TicketRepository.add_answers(
                ticket_id=ticket_id,
                question_text=item.custom_id,
                answer=item.value
            )

        await TicketEmbed().send(interaction, channel, number+1, answers, ticket_id)

        member = interaction.user
        await channel.set_permissions(
            member,
            view_channel=True,
            send_messages=True
        )

        TicketRepository.add_user(
            ticket_id=ticket_id,
            user_id=member.id,
            role="author",
            joined_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
        
        await interaction.edit_original_response(
            content=f"Тикет создан! {channel.mention}"
            )   

class TicketEditModal(ui.Modal):
    def __init__(self, ticket_id):
        super().__init__(title="Заполните анкету",timeout=None)

        self.ticket_id = ticket_id

        self.question = {
            "1": {
                "id": "Ваш игровой никнейм",
                "label": "Ваш игровой никнейм",
                "placeholder": "Введите ваш никнейм...",
                "style": discord.TextStyle.short,
                "required": True,
                "max_length": 27,
                "min_length": 3
            },
            "2": {
                "id": "Ваш возраст",
                "label": "Ваш возраст",
                "placeholder": "Введите ваш возраст...",
                "style": discord.TextStyle.short,
                "required": True,
                "max_length": 2,
                "min_length": 2
            },
            "3": {
                "id": "Откуда узнали о проекте?",
                "label": "Откуда узнали о проекте?",
                "placeholder": "Введите ваш ответ...",
                "style": discord.TextStyle.paragraph,
                "required": False,
                "max_length": 100,
                "min_length": 0
            },
            "4": {
                "id": "О себе",
                "label": "О себе",
                "placeholder": "Введите ваш ответ...",
                "style": discord.TextStyle.paragraph,
                "required": True,
                "max_length": 1000,
                "min_length": 100,
            },
        }

        len_question=len(self.question)

        for i in range(1, len_question + 1):
            question = self.question[str(i)]
            question["default"] = TicketRepository.get_answer(
                ticket_id=self.ticket_id,
                question_text=question["id"]
                )
        
        for i in range(1, len_question+1):
            text_input = ui.TextInput(
                label=self.question[str(i)]["label"],
                placeholder=self.question[str(i)]["placeholder"],
                style=self.question[str(i)]["style"],
                required=self.question[str(i)]["required"],
                max_length=self.question[str(i)]["max_length"],
                min_length=self.question[str(i)]["min_length"],
                custom_id=self.question[str(i)]["id"],
                default=self.question[str(i)]["default"],
            )

            self.add_item(text_input)


    

    async def on_submit(self, interaction: discord.Interaction):

        await interaction.message.delete()

        await interaction.response.send_message(
                    "Laminaris Bot рабоатает ...", ephemeral=True
                )
        
        answers = {}

        TicketRepository.delete_all_answers(ticket_id=self.ticket_id)

        for item in self.children:
            answers[item.custom_id] = item.value
            TicketRepository.add_answers(
                            ticket_id=self.ticket_id,
                            question_text=item.custom_id,
                            answer=item.value
                        )

        await TicketEmbed().send(interaction, interaction.channel, self.ticket_id, answers, self.ticket_id)

        await interaction.edit_original_response(
            content="Тикет изменён"
            )   




