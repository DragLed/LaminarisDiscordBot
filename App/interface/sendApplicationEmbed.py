import discord

from ui.request_server.embed.application import TicketApplicationEmbed as Server
from ui.tickets_simple.embed.applicationSupport import TicketApplicationEmbed as Support
from ui.tickets_simple.embed.applicationStaff import TicketApplicationEmbed as Staff
from ui.court.embed.application import TicketApplicationEmbed as Court

from Repository.database.panel_messagesRepository import PanelMessagesRepository as PanelMessagesRepository


import os
from dotenv import load_dotenv

load_dotenv()

channel_Support_id = int(os.getenv("SUPPORT_CHANNEL"))
channel_Server_id = int(os.getenv("SERVER_CHANNEL"))
channel_Staff_id = int(os.getenv("STAFF_CHANNEL"))
channel_Court_id = int(os.getenv("COURT_CHANNEL"))



async def sendApplicationEmbed(bot):
    await TicketServerApplicationEmbed(bot)
    await TicketSupportApplicationEmbed(bot)
    await TicketStaffApplicationEmbed(bot)
    await TicketCourtApplicationEmbed(bot)

async def TicketServerApplicationEmbed(bot):
    result = PanelMessagesRepository().get_panel_message_id("server_application")
    message_id = result[0] if result else None
    channel = bot.get_channel(channel_Server_id)
    repository = PanelMessagesRepository()

    message = None

    if message_id:
        try:
            message = await channel.fetch_message(message_id)
        except discord.NotFound:
            repository.delete_panel_message("server_application")
            message = None
        except discord.HTTPException:
            message = None

    if message is None:
        message = await Server.send(channel)

        repository.add_panel_message(
            "server_application",
            channel.id,
            message.id
        )
    else:
        view = await Server.build()
        await message.edit(view=view)


async def TicketSupportApplicationEmbed(bot):
    result = PanelMessagesRepository().get_panel_message_id("support_application")
    message_id = result[0] if result else None
    channel = bot.get_channel(channel_Support_id)
    repository = PanelMessagesRepository()

    message = None

    if message_id:
        try:
            message = await channel.fetch_message(message_id)
        except discord.NotFound:
            repository.delete_panel_message("support_application")
            message = None
        except discord.HTTPException:
            message = None

    if message is None:
        message = await Support.send(channel)

        repository.add_panel_message(
            "support_application",
            channel.id,
            message.id
        )
    else:
        view, select = await Support.build()
        await message.edit(view=view)
        bot.add_view(select)


async def TicketStaffApplicationEmbed(bot):
    result = PanelMessagesRepository().get_panel_message_id("staff_application")
    message_id = result[0] if result else None
    channel = bot.get_channel(channel_Staff_id)
    repository = PanelMessagesRepository()

    message = None

    if message_id:
        try:
            message = await channel.fetch_message(message_id)
        except discord.NotFound:
            repository.delete_panel_message("staff_application")
            message = None
        except discord.HTTPException:
            message = None

    if message is None:
        message = await Staff.send(channel)

        repository.add_panel_message(
            "staff_application",
            channel.id,
            message.id
        )
    else:
        view, select = await Staff.build()
        await message.edit(view=view)
        bot.add_view(select)


async def TicketCourtApplicationEmbed(bot):
    result = PanelMessagesRepository().get_panel_message_id("court_application")
    message_id = result[0] if result else None
    channel = bot.get_channel(channel_Court_id)
    repository = PanelMessagesRepository()

    message = None

    if message_id:
        try:
            message = await channel.fetch_message(message_id)
        except discord.NotFound:
            repository.delete_panel_message("court_application")
            message = None
        except discord.HTTPException:
            message = None

    if message is None:
        message = await Court.send(channel)

        repository.add_panel_message(
            "court_application",
            channel.id,
            message.id
        )
    else:
        view = await Court.build()
        await message.edit(view=view)
