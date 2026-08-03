import discord

from discord.ext import commands

from interface.sendApplicationEmbed import sendApplicationEmbed

import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = '/'
intents = discord.Intents.all()


bot = commands.Bot(command_prefix=PREFIX, intents=intents)

@bot.event
async def on_ready():
    await sendApplicationEmbed(bot)
    print(f'Logged in as {bot.user.name} - {bot.user.id}')
    print('------')
    print('Bot is ready!')
bot.run(TOKEN)