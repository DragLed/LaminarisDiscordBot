import discord
from discord.ext import commands


from Repository.request_server.ui.embed.application import TicketApplicationEmbed as Server
from Repository.tickets_simple.ui.embed.applicationSupport import TicketApplicationEmbed as Support
from Repository.tickets_simple.ui.embed.applicationStaff import TicketApplicationEmbed as Staff

from config.ids import MAIN_REQUEST_CHANNEL as channel_id

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = '/'
intents = discord.Intents.all()

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    channel = bot.get_channel(channel_id)
    await Support().send(channel)
    await Server().send(channel)
    await Staff().send(channel)
    # channel_category = bot.get_channel(1531417243748139109).channels
    # for channel in channel_category:
    #     await channel.delete()
bot.run(TOKEN)