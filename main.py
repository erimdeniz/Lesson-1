import discord
import random

from discord.ext import commands # 1. Komut sistemini (Bot sınıfını) içe

from bot_logic import gen_pass # 2. Kendi yazdığımız şifre üretme

intents = discord.Intents.default() # 3. Botun temel izinlerini ayarlar
intents.message_content = True # 4. Botun sohbet mesajlarının içeriğini

bot = commands.Bot(command_prefix='$', intents=intents) # 5. Ön eki '$' olan botu

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık!') # 6. Bot başarıyla

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba {bot.user}! Ben bir Discord sohbet botuyum!')
@bot.command()
async def pasw(ctx, uzunluk: int = 10): # 7. Kullanıcı sayı
    await ctx.send(f'Oluşturulan şifre: {gen_pass(uzunluk)}')

@bot.command()
async def rastgele(ctx):
    value = random.randint(1, 6)
    await ctx.send(value)


bot.run("YOUR TOKEN") 
