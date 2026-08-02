import discord

from discord.ext import commands


from Repository.request_server.ui.embed.application import TicketApplicationEmbed as Server
from Repository.tickets_simple.ui.embed.applicationSupport import TicketApplicationEmbed as Support
from Repository.tickets_simple.ui.embed.applicationStaff import TicketApplicationEmbed as Staff

from config.ids import SUPPORT_CHANNEL as channel_Support_id
from config.ids import SERVER_CHANNEL as channel_Server_id
from config.ids import STAFF_CHANNEL as channel_Staff_id
from config.ids import TICKETS_CATEGORY as tickets_category_id

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = '/'
intents = discord.Intents.all()

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    channel_Support = bot.get_channel(channel_Support_id)
    channel_Server = bot.get_channel(channel_Server_id)
    channel_Staff = bot.get_channel(channel_Staff_id)
    await channel_Support.purge(limit=5)
    await Support().send(channel_Support)
    await channel_Server.purge(limit=5)
    await Server().send(channel_Server)
    await channel_Staff.purge(limit=5)
    await Staff().send(channel_Staff)
    # channel_category = bot.get_channel(tickets_category_id).channels
    # for channel in channel_category:
    #     await channel.delete()
bot.run(TOKEN)