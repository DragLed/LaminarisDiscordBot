async def CreateTextChannel(name, interaction):
    guild = interaction.guild
    
    try:
        channel = await guild.create_text_channel(
            name=name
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

