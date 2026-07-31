from interface.rcon import sendCommandRcon
from discord import ui
import discord

from Repository.request_server.ui.embed.ls import  TicketLSEmbed
from Repository.request_server.ui.embed.logs import LogsEmbed



from Repository.request_server.ui.modal.index import TicketModal, TicketEditModal

class CreateTicketButton(ui.Button):
    def __init__(self):
        super().__init__(
            label="✏️ Подать заявку",
            style=discord.ButtonStyle.secondary,
            custom_id="createTicket"
        )

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(1531444254034100337) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_modal(TicketModal())
        else:
            await interaction.response.send_message("Вы уже приняты на сервер)))", ephemeral=True)

        

class EditTicketButton(ui.Button):
    def __init__(self, answers, owner):
        super().__init__(
            label="✏️ Изменить",
            style=discord.ButtonStyle.secondary,
            custom_id="editTicket"
        )
        self.answers = answers
        self.owner = owner

    async def callback(self, interaction: discord.Interaction):
        

        if interaction.user == self.owner:
            await interaction.response.send_modal(TicketEditModal(self.answers))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)


        

class ClaimTicketButton(ui.Button):
    def __init__(self, owner, nickname):
        super().__init__(
            label="✅ Принять",
            style=discord.ButtonStyle.green,
            custom_id="сlaimTicket"
        )

        self.owner = owner
        self.nickname = nickname

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(1531463991967092856) 

        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите принятие тикета",view=ClaimTicketBtn(self.owner, self.nickname))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)

        
class ClaimTicketBtn(ui.View):
    def __init__(self, owner, nickname):
            super().__init__(timeout=None)
            self.owner = owner
            self.nickname = nickname

    @ui.button(label="Отмена",row=0, style=discord.ButtonStyle.danger)
    async def first_button_callback3(self, interaction, button):
        await interaction.message.delete()
        
    @ui.button(label="Принять тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):

        member = self.owner
        old_role = interaction.guild.get_role(1531444254034100337)
        new_role = interaction.guild.get_role(1529905110317142036) 

        sendCommandRcon(f"whitelist add {self.nickname}") 

        await member.remove_roles(old_role)
        await member.add_roles(new_role)

        await TicketLSEmbed().send(interaction)

        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(1529900459769462914)
        await LogsEmbed.send(interaction, channel,self.owner, "Принят")

        
        
class CloseTicketButton(ui.Button):
    def __init__(self, owner):
        super().__init__(
            label="❌ Отклонить",
            style=discord.ButtonStyle.danger,
            custom_id="CloseTicket"
        )

        self.owner = owner

    async def callback(self, interaction: discord.Interaction):
        owner_role = interaction.guild.get_role(1531463991967092856) 
        
        if owner_role in interaction.user.roles:
            await interaction.response.send_message("Подтвердите отклонение тикета",view=CloseTicketBtn(self.owner))
        else:
            await interaction.response.send_message("Недостаточно прав", ephemeral=True)
        
class CloseTicketBtn(ui.View):


    def __init__(self, owner):
            super().__init__(timeout=None)
            self.owner = owner

    @ui.button(label="Отмена",row=0, style=discord.ButtonStyle.danger)
    async def first_button_callback3(self, interaction, button):
        await interaction.message.delete()
        
    

    @ui.button(label="Отклонить тикет",row=0, style=discord.ButtonStyle.green)
    async def first_button_callback(self, interaction, button):
        
        print(f"Ticket deleted: {interaction.channel.name} (ID: {interaction.channel.id})")
        guild = interaction.guild
        channel = guild.get_channel(1529900459769462914)
        await LogsEmbed.send(interaction, channel,self.owner, "Отклонён")
        

