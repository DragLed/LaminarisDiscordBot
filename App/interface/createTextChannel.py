import discord
import os

from dotenv import load_dotenv

load_dotenv()

staff_role = os.getenv("STAFF_ROLE")



async def CreateTextChannel(name: str, interaction: discord.Interaction):
    guild = interaction.guild

    role = guild.get_role(staff_role)

    overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        role: discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            read_message_history=True,
            attach_files=True,
            embed_links=True,
            add_reactions=True,
        ),
        guild.me: discord.PermissionOverwrite(
            view_channel=True,
            send_messages=True,
            manage_channels=True,
            manage_messages=True,
            read_message_history=True,
        ),
    }

    try:
        channel = await guild.create_text_channel(
            name=name,
            overwrites=overwrites,
        )
    except Exception as e:
        print(e)
        await interaction.response.send_message(
            "Произошла ошибка при создании канала. Пожалуйста, попробуйте снова.",
            ephemeral=True,
        )
        return None

    print(f"Ticket Created: {channel.name}")
    return channel