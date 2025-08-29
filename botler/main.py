from dotenv import load_dotenv
import os, discord, traceback
from discord.ext import commands

load_dotenv()
bot = discord.Bot(debug_guilds=[691854254918336522])

cog_list = [
    'tasks'
]

def load_all():
    for cog in cog_list:
        if cog not in bot.extensions:
            bot.load_extension(f'cogs.{cog}')

@bot.event
async def on_ready():
    print(f"{bot.user} is ready and online!")

@bot.slash_command(description="Reload cogs")
@commands.is_owner()
async def reload(ctx, name: str = discord.Option(str, "Cog name or 'all'")):
    try:
        if name == 'all':
            for ext in list(bot.extensions):
                bot.reload_extensions(ext)
        else:
            ext = name if name.startswith("cogs.") else f"cogs.{name}"
            bot.reload_extension(ext)
        await ctx.respond("Cog(s) reloaded", ephemeral=True)
    except Exception:
        await ctx.respond(f"x\n```py\n{traceback.format_exc()}\n```", ephemeral=True)

bot.run(os.getenv('TOKEN'))