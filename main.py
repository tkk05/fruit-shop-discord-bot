import discord, os
from discord.ext import commands
import config

bot = commands.Bot(command_prefix='?&', intents=discord.Intents.all())

@bot.event
async def on_ready():
    print('Bot is Online!')
    cogs_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cogs')
    for file in os.listdir(cogs_dir):
        if file.endswith('.py'):
            await bot.load_extension(f"cogs.{file[:-3]}")
            print(file, 'loaded')
        else:
            print(file, 'ignored')
            
@bot.command(name = 'load')
@commands.has_role(config.Admin_ID)
async def load(ctx, *, extensions):
    cogs_list = list(extensions.split())
    for cogs in cogs_list:
        await bot.load_extension(f'cogs.{cogs}')
        await ctx.send(f'{extensions} loaded')
        print(cogs, 'loaded')

@bot.command(name = 'unload')
@commands.has_role(config.Admin_ID)
async def unload(ctx, *, extensions):
    cogs_list = list(extensions.split())
    for cogs in cogs_list:
        await bot.unload_extension(f'cogs.{cogs}')
        await ctx.send(f'{extensions} unloaded')
        print(cogs, 'unloaded')

@bot.command(name = 'reload')
@commands.has_role(config.Admin_ID)
async def reload(ctx, *, extensions):
    cogs_list=list(extensions.split())
    for cogs in cogs_list:
        await bot.unload_extension(f'cogs.{cogs}')
        await bot.load_extension(f'cogs.{cogs}')
        await ctx.send(f'{extensions} reloaded')
        
        print(cogs, 'reloaded')

bot.run(config.Test_TOKEN)
