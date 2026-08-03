from mcrcon import MCRcon


import os
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("RCON_HOST")
password = os.getenv("RCON_PASSWORD")
port = int(os.getenv("RCON_PORT"))

mc = MCRcon(host, password, port)

def sendCommandRcon(command: str):
    mc.connect()
    print(mc.command(command))
    mc.disconnect()
