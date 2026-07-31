from discord import ui
import discord


class TicketApplicationEmbed():
    @staticmethod
    async def send(channel):
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.green())

        img = ui.MediaGallery()
        img.add_item(media="https://media.discordapp.net/attachments/1523846284392271984/1531389632011309157/937e44e9970b1dd3.png?ex=6a69093c&is=6a67b7bc&hm=806f9c8091c589a37a74ae2557f066c8f0766559b3238db9dbc558b3df7fa277&=&format=webp&quality=lossless")

        container.add_item(img)

        from Repository.request_server.ui.button.index import CreateTicketButton

        section1 = ui.Section(
            accessory=CreateTicketButton()
            )
        section1.add_item(ui.TextDisplay("## 🎮 Подать заявку на сервер"))
        section1.add_item(
            ui.TextDisplay(
                ">>> Наш сервер **является приватным** — мы тщательно отбираем "
                "участников, чтобы **сохранить дружескую** и безопасную "
                "**атмосферу**. Уделите заполнению заявки **максимальное "
                "внимание**, ведь она — **первое впечатление о вас**!"
            )
    )
        container.add_item(section1)
        container.add_item(ui.Separator())
        section2 = ui.Section(
            accessory=ui.Button(
                label="💳 Купить проходку", 
                style=discord.ButtonStyle.secondary, 
                url="https://laminaris.millida.trade/"
                )
        )
        
        section2.add_item(ui.TextDisplay("## 🛒 Приобрести проходку"))
        section2.add_item(ui.TextDisplay(
                ">>> Если вы не хотите ждать рассмотрения заявки, вы " \
                "можете приобрести проходку на сервер за 200 " \
                "рублей. Для этого перейдите в магазин сервера, " \
                "ознакомьтесь с товарам и следуйте инструкциям " \
                "для оплаты."))

        container.add_item(ui.TextDisplay("## ❗Важные моменты:"))
        container.add_item(ui.TextDisplay(
                ">>> 1. Заявку можно подать **лишь раз в неделю.**\n"
                "2. **Не пишите** администраторам о статусе заявки. Проверка проходит **с 16:00 по 22:00** каждый день по Московскому времени.\n"
                "3. Развёрнутые вопросы **требуют** полных и **осмысленных** ответов. **Краткие** или шаблонные заявки отклоняются."
                ))
        container.add_item(ui.Separator())
        container.add_item(section2)
        container.add_item(ui.TextDisplay("-# Надеемся, ваша заявка станет началом долгого, и увлекательного путешествия в мире Laminaris ✨"))

        layout.add_item(container)

        await channel.send(view=layout)

