
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"S2 Fair conectado como {bot.user}")

@bot.command()
async def painel(ctx):
    embed = discord.Embed(
        title="⚽ S2 FAIR | FILA 1X1",
        description="Entre na fila e encontre seu adversário!",
        color=discord.Color.red()
    )
    embed.add_field(name="Plataforma", value="eFootball Mobile")
    embed.add_field(name="Organização", value="Sem Fair Play")
    await ctx.send(embed=embed)

bot.run("COLOQUE_SEU_TOKEN_AQUI")
