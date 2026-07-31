from config.ids import TICKETS_CATEGORY as channel_category_id


async def CreateTextChannel(name, interaction):
    guild = interaction.guild
    channel_category = guild.get_channel(channel_category_id)
    
    try:
        channel = await guild.create_text_channel(
            name=name,
            category=channel_category
        )
    except Exception as e:
        print(e)
        await interaction.response.send_message(
        "Произошла ошибка при создании канала. Пожалуйста, попробуйте снова.",
        ephemeral=True
        )
        return None
    print(f"Ticket Created: {channel.name}")
    return channel

