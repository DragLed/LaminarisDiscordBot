# LaminarisDiscordBot

Discord-бот для сервера **Laminaris**, написанный на Python.
Проект создан для автоматизации серверных процессов, улучшения взаимодействия с пользователями и удобного управления внутренними системами бота.

## Возможности

* Работа через Discord API
* Поддержка интерактивных элементов: кнопки, селекты, модальные окна
* Интеграция с Minecraft RCON
* Работа с базой данных SQLite
* Асинхронная архитектура
* Поддержка конфигурации через `.env`
* Разделение кода по модулям

## Технологии

* Python 3.11+
* `discord.py`
* `discord`
* `aiohttp`
* `aiosqlite`
* `python-dotenv`
* `mcrcon`
* `watchdog`

## Установка

### 1. Клонируйте репозиторий

```bash
git clone https://github.com/DragLed/LaminarisDiscordBot.git
cd LaminarisDiscordBot
```

### 2. Создайте виртуальное окружение

```bash
python -m venv venv
```

### 3. Активируйте окружение

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Установите зависимости

```bash
pip install -r requirements.txt
```

### 5. Настройте переменные окружения

Создайте файл `.env` и добавьте туда нужные значения, например:

```env
TOKEN=your_discord_bot_token
RCON_HOST=127.0.0.1
RCON_PORT=25575
RCON_PASSWORD=your_rcon_password
```

## Запуск

```bash
python App/main.py
```

Если у тебя точка входа называется иначе, замени путь на нужный файл запуска.

## Структура проекта

```bash
LaminarisDiscordBot/
├── App/
├── .gitignore
├── requirements.txt
└── README.md
```

## Безопасность

Не загружайте в репозиторий:

* `.env`
* токен Discord-бота
* RCON-пароль
* локальные базы данных
* временные файлы и логи

## Лицензия

Проект распространяется без указанной лицензии.
Перед использованием в публичных целях добавьте `LICENSE`.

## Автор

**DragLed**
