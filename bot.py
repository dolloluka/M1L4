import discord
import random
import asyncio
from discord.ext import commands
from config import TOKEN
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)
@bot.command()
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    await ctx.send(member.avatar.url)

@bot.command()
async def coin(ctx):
    mesaj = await ctx.send("🪙 Yazı-Tura atılıyor...")

    await asyncio.sleep(1)

    sonuc = random.choice(["Yazı", "Tura"])

    if sonuc == "Yazı":
        await mesaj.edit(content="🪙 **YAZI!**")
    else:
        await mesaj.edit(content="🪙 **TURA!**")
        
bot.run(TOKEN)