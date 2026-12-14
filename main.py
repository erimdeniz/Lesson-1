import discord
import random

from discord.ext import commands

from bot_logic import gen_pass 

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık!')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba {bot.user}! Ben bir Discord sohbet botuyum!')
@bot.command()
async def pasw(ctx, uzunluk: int = 10):
    await ctx.send(f'Oluşturulan şifre: {gen_pass(uzunluk)}')

@bot.command()
async def rastgele(ctx):
    value = random.randint(1, 6)
    await ctx.send(value)


bot.run("YOUR TOKEN") 
