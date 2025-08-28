import discord
from discord.ext import commands
import os

# Intents für Nachrichten-Inhalte aktivieren
intents = discord.Intents.default()
intents.message_content = True

# Bot erstellen mit Prefix "!"
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot {bot.user} ist online!")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# Bot starten mit Token aus Environment Variable
bot.run(os.getenv("TOKEN"))
