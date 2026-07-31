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

        answers = {}

        for item in self.children:
            answers[item.custom_id] = item.value


        number = TicketRepository.count_tickets()
        

        

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        nameTextChannel =f"Тикет-{"Заявка на сервер"}-{(number + 1):04d}"
        channel = await CreateTextChannel(nameTextChannel,interaction)

        TicketRepository.add_ticket(
                    user_id=interaction.user.id,
                    channel_id=channel.id,
                    ticket_type="Заявка на сервер",
                    created_at=created_at
                )

        await TicketEmbed().send(interaction, channel, number+1, answers)

        member = interaction.user
        await channel.set_permissions(
            member,
            view_channel=True,
            send_messages=True
        )
        
        await interaction.edit_original_response(
            content=f"Тикет создан! {channel.mention}"
            )   



class TicketEditModal(ui.Modal):
    def __init__(self, answers: dict):
        super().__init__(title="Заполните анкету",timeout=None)

        self.answers=answers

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
            question["default"] = answers.get(question["id"], "")
        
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

        for item in self.children:
            answers[item.custom_id] = item.value

        await TicketEmbed().send(interaction, interaction.channel, interaction.channel.name.split("-")[-1], answers)

        await interaction.edit_original_response(
            content="Тикет изменён"
            )   




