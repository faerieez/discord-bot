import discord
import os

intents = discord.Intents.default()
intents.members = True  # Make sure you enable the "Server Members Intent" in your bot settings on Discord

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}!')

@client.event
async def on_member_join(member):
    channel = client.get_channel(1408360538236391424)  # Replace with your welcome channel ID
    if channel:
        await channel.send(f"Welcome to the server, {member.mention}!")

client.run(os.getenv("MTQwOTI5NTYzMTEzODI5MTg3NQ.GKJTVR.P48rlAU5ECQrKVybXMuC-UwO-Yb7MyABhogNAw"))
