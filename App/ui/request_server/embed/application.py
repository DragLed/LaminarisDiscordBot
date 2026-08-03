from discord import ui
import discord


class TicketApplicationEmbed():
    @staticmethod
    async def build():
        layout = ui.LayoutView(timeout=None)
        container = ui.Container(accent_color=discord.Colour.brand_green())

        img = ui.MediaGallery()
        img.add_item(media="https://i.postimg.cc/yYdFMXDw/banner-zaavkau.png")

        container.add_item(img)

        from ui.request_server.button.index import CreateTicketButton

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
                "ознакомьтесь с товарами и следуйте инструкциям " \
                "для оплаты."))

        container.add_item(ui.TextDisplay("## ❗Важные моменты:"))
        container.add_item(ui.TextDisplay(
                ">>> 1. Заявку можно подать **лишь раз в неделю.**\n"
                "2. **Не пишите** администраторам о статусе заявки. Проверка проходит **с 16:00 по 22:00** каждый день по московскому времени.\n"
                "3. Развёрнутые вопросы **требуют** полных и **осмысленных** ответов. **Краткие** или шаблонные заявки отклоняются."
                ))
        container.add_item(ui.Separator())
        container.add_item(section2)
        container.add_item(ui.TextDisplay("-# Надеемся, ваша заявка станет началом долгого и увлекательного путешествия в мире Laminaris ✨"))

        layout.add_item(container)

        return layout

    @staticmethod
    async def send(channel):
        layout = await TicketApplicationEmbed.build()
        return await channel.send(view=layout)

