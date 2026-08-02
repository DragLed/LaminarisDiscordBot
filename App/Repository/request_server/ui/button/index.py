from interface.rcon import sendCommandRcon
from discord import ui
import discord
from datetime import datetime

from Repository.request_server.ui.embed.ls import  TicketLSEmbed
from Repository.request_server.ui.embed.logs import LogsEmbed
from Repository.request_server.ui.embed.ticket import TicketEmbed

from config.ids import LOG_CHANNEL as channel_id
from config.ids import UNVERIFIED_ROLE as old_member_role
from config.ids import MEMBER_ROLE as member_role
from config.ids import STAFF_ROLE as staff_role

from Repository.database.TicketRepository import TicketRepository

from Repository.request_server.ui.modal.index import TicketModal, TicketEditModal

TicketRepository = TicketRepository()
class CreateTicketButton(ui.Button):
    def __init__(self):
        super().__init__(
            emoji="✏️",
            label="Подать заявку",
            style=discord.ButtonStyle.secondary,
            custom_id="createTicket"
        )

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(old_member_role) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_modal(TicketModal())
        else:
            await interaction.response.send_message("🚫 Вы уже учатник проекта!", ephemeral=True)

        

class EditTicketButton(ui.Button):
    def __init__(self, ticket_id):
        super().__init__(
            emoji="✏️",
            label="Изменить",
            style=discord.ButtonStyle.secondary,
            custom_id="editTicket"
        )
        self.ticket_id = ticket_id
        

    async def callback(self, interaction: discord.Interaction):
        ticket_author = TicketRepository.get_author(ticket_id=self.ticket_id)
        user = interaction.guild.get_member(ticket_author[2])

        if interaction.user == user:
            await interaction.response.send_modal(TicketEditModal(self.ticket_id))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

class TakeToWorkTicketButtonDisable(ui.Button):
    def __init__(self, label):
        super().__init__(
            emoji="🔎",
            label=label,
            style=discord.ButtonStyle.gray,
            disabled=True,
            custom_id="TakeToWorkDisable"
        )
class TakeToWorkTicketButton(ui.Button):
    def __init__(self, ticket_id):
        super().__init__(
            emoji="🔎",
            label="Взять в работу",
            style=discord.ButtonStyle.gray,
            custom_id="TakeToWork"
        )

        self.ticket_id = ticket_id

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 
        
        if owner_role in interaction.user.roles:

            try: 
                TicketRepository.add_user(
                    ticket_id=self.ticket_id,
                    user_id=interaction.user.id,
                    role="staff",
                    joined_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                )
            except Exception as e:
                print(f"Error adding user to ticket: {e}")
                await interaction.response.send_message("Ошибка при добавлении вас в тикет.", ephemeral=True)
                return

            respone = TicketRepository.get_answers(
                self.ticket_id
            )

            answers = {}

            for item in respone:
                answers[item[2]] = item[3]

            await interaction.response.send_message("Тикет в работе", ephemeral=True)
            await interaction.message.delete()
            await TicketEmbed().send(interaction, interaction.channel, self.ticket_id)

        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)
        
        

class ClaimTicketButton(ui.Button):
    def __init__(self, owner, nickname, ticket_id):
        super().__init__(
            emoji="✅",
            label="Принять",
            style=discord.ButtonStyle.green,
            custom_id="сlaimTicket"
        )

        self.owner = owner
        self.nickname = nickname
        self.ticket_id = ticket_id

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите принятие тикета",view=ClaimTicketBtn(self.owner, self.nickname, self.ticket_id), ephemeral=True)
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

        
class ClaimTicketBtn(ui.View):
    def __init__(self, owner, nickname, ticket_id):
            super().__init__(timeout=None)
            self.owner = owner
            self.nickname = nickname
            self.ticket_id = ticket_id
        
    @ui.button(label="Принять тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):

        member = self.owner
        old_role = interaction.guild.get_role(old_member_role)
        new_role = interaction.guild.get_role(member_role) 

        sendCommandRcon(f"whitelist add {self.nickname}") 

        TicketRepository.close_ticket(
            id=self.ticket_id,
            closed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            closed_by=interaction.user.id,
            status="Принят"
        )

        await member.remove_roles(old_role)
        await member.add_roles(new_role)

        await TicketLSEmbed().send(interaction, self.ticket_id)

        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(channel_id)
        await LogsEmbed.send(interaction, channel, self.ticket_id)

    @ui.button(label="Нет",row=0, style=discord.ButtonStyle.blurple)
    async def first_button_callback3(self, interaction, button):
        await interaction.response.edit_message(
            content="Действие отменено.",
            view=None
        )
                
        
class CloseTicketButton(ui.Button):
    def __init__(self, owner, ticket_id):
        super().__init__(
            label="❌ Отклонить",
            style=discord.ButtonStyle.danger,
            custom_id="CloseTicket"
        )

        self.owner = owner
        self.ticket_id = ticket_id

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 
        
        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите отклонение тикета",view=CloseTicketBtn(self.owner, self.ticket_id), ephemeral=True)
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

class CloseTicketBtn(ui.View):


    def __init__(self, owner, ticket_id):
            super().__init__(timeout=None)

            self.owner = owner
            self.ticket_id = ticket_id

    @ui.button(label="Отклонить тикет",row=0, style=discord.ButtonStyle.danger)
    async def first_button_callback(self, interaction, button):
        
        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(channel_id)
        TicketRepository.close_ticket(
                    id=self.ticket_id,
                    closed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    closed_by=interaction.user.id,
                    status="Отклонён"
                )
        await LogsEmbed.send(interaction, channel, self.ticket_id)
        
    @ui.button(label="Нет",row=0, style=discord.ButtonStyle.blurple)
    async def first_button_callback3(self, interaction, button):
        await interaction.response.edit_message(
            content="Действие отменено.",
            view=None
        )
