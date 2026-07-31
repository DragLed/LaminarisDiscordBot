from discord import ui
import discord

from Repository.request_staff.ui.embed.logs import LogsEmbed


from config.ids import STAFF_ROLE as staff_role

class ClaimTicketButton(ui.Button):
    def __init__(self, owner,ticket_type):
        super().__init__(
            label="✅ Принять",
            style=discord.ButtonStyle.green,
            custom_id="сlaimTicket"
        )

        self.owner = owner
        self.ticket_type = ticket_type

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите принятие тикета",view=ClaimTicketBtn(self.owner, self.ticket_type))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

        
class ClaimTicketBtn(ui.View):
    def __init__(self, owner, ticket_type):
            super().__init__(timeout=None)
            self.owner = owner
            self.ticket_type = ticket_type

    @ui.button(label="Отмена",row=0, style=discord.ButtonStyle.danger)
    async def first_button_callback3(self, interaction, button):
        await interaction.message.delete()
        
    @ui.button(label="Принять тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):
        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(1529900459769462914)
        await LogsEmbed.send(interaction, channel,self.owner, "Принят", self.ticket_type)

        
        
class CloseTicketButton(ui.Button):
    def __init__(self, owner, ticket_type):
        super().__init__(
            label="❌ Отклонить",
            style=discord.ButtonStyle.danger,
            custom_id="CloseTicket"
        )

        self.owner = owner
        self.ticket_type = ticket_type

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(staff_role) 
        
        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите отклонение тикета",view=CloseTicketBtn(self.owner, self.ticket_type))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)
        
class CloseTicketBtn(ui.View):


    def __init__(self, owner, ticket_type):
            super().__init__(timeout=None)
            self.owner = owner
            self.ticket_type = ticket_type

    @ui.button(label="Отмена",row=0, style=discord.ButtonStyle.danger)
    async def first_button_callback3(self, interaction, button):
        await interaction.message.delete()
        
    

    @ui.button(label="Отклонить тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):
        
        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(1529900459769462914)
        await LogsEmbed.send(interaction, channel,self.owner, "Отклонён", self.ticket_type)
        

