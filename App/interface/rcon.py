from mcrcon import MCRcon
import os

from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("RCON_HOST")
PASSWORD = os.getenv("RCON_PASSWORD")
PORT = int(os.getenv("RCON_PORT", "25575"))


def send_command_rcon(command: str) -> str:
    """
    Отправляет команду на Minecraft-сервер через RCON.

    Args:
        command: Команда для выполнения.

    Returns:
        Ответ сервера на выполненную команду.

    Raises:
        ConnectionError: Если не удалось подключиться к RCON.
        RuntimeError: Если произошла ошибка при выполнении команды.
    """

    mc = MCRcon(HOST, PASSWORD, PORT)

    try:
        mc.connect()
        return mc.command(command)

    except Exception as e:
        raise RuntimeError(f"Не удалось выполнить RCON-команду: {e}") from e

    finally:
        try:
            mc.disconnect()
        except Exception:
            # Игнорируем ошибку, если соединение не успело открыться
            pass