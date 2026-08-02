from discord import ui
import discord

from Repository.tickets_simple.ui.embed.logs import LogsEmbed
from Repository.tickets_simple.ui.embed.ticket import TicketEmbed
from Repository.database.TicketRepository import TicketRepository
from datetime import datetime

from config.ids import STAFF_ROLE as staff_role
from config.ids import LOG_CHANNEL as LOGS


TicketRepository = TicketRepository()


class ClaimTicketButton(ui.Button):
    def __init__(self, ticket_id):
        super().__init__(
            emoji="✅",
            label="Принять",
            style=discord.ButtonStyle.green,
            custom_id="сlaimTicket"
        )

        self.ticket_id = ticket_id

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите принятие тикета",view=ClaimTicketBtn(self.ticket_id), ephemeral=True)
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

        
class ClaimTicketBtn(ui.View):
    def __init__(self, ticket_id):
            super().__init__(timeout=None)
  
            self.ticket_id = ticket_id

    @ui.button(label="Принять тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):

        TicketRepository.close_ticket(
                    id=self.ticket_id,
                    closed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    closed_by=interaction.user.id,
                    status="Принят"
                )

        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(LOGS)
        await LogsEmbed.send(interaction, channel, self.ticket_id)

    @ui.button(label="Нет",row=0, style=discord.ButtonStyle.blurple)
    async def first_button_callback3(self, interaction, button):
        await interaction.response.edit_message(
                    content="Действие отменено.",
                    view=None
                )
        
class CloseTicketButton(ui.Button):
    def __init__(self, ticket_id):
        super().__init__(
            emoji="❌",
            label="Отклонить",
            style=discord.ButtonStyle.danger,
            custom_id="CloseTicket"
        )

        self.ticket_id = ticket_id

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 
        
        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите отклонение тикета",view=CloseTicketBtn(self.ticket_id), ephemeral=True)
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)
        
class CloseTicketBtn(ui.View):
    def __init__(self, ticket_id):
            super().__init__(timeout=None)
            self.ticket_id = ticket_id
        
    @ui.button(label="Отклонить тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):

        TicketRepository.close_ticket(
                            id=self.ticket_id,
                            closed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            closed_by=interaction.user.id,
                            status="Отклонён"
                        )
        
        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(LOGS)
        await LogsEmbed.send(interaction, channel, self.ticket_id)
        
    @ui.button(label="Нет",row=0, style=discord.ButtonStyle.blurple)
    async def first_button_callback3(self, interaction, button):
        await interaction.response.edit_message(
                    content="Действие отменено.",
                    view=None
                )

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
    def __init__(self, ticket_id, ):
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


            await interaction.response.send_message("Тикет в работе", ephemeral=True)
            await interaction.message.delete()
            await TicketEmbed().send(interaction, interaction.channel, self.ticket_id)

        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)
        
        
