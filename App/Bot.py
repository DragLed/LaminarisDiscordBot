import discord
from discord.ext import commands


from Repository.request_staff.ui.embed.application import TicketApplicationEmbed as staff
from Repository.request_server.ui.embed.application import TicketApplicationEmbed as server

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = '/'
intents = discord.Intents.all()

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    channel = bot.get_channel(1529749463906914445)
    await staff().send(channel)
    # await server().send(channel)
    # channel_category = bot.get_channel(1531417243748139109).channels
    # for channel in channel_category:
    #     await channel.delete()
bot.run(TOKEN)