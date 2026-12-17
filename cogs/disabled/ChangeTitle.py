import discord
from discord.ext import commands
import config

class ChangeTitle(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.channel = 1323605692405252118  # <#✿．🎀，칭호변경>
    
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.channel.id != self.channel:
            return
        
        member = message.author
        if member.bot:
            return
        
        original = message.author.nick.split('〛')
        change = f"〚 {message.content} 〛{original[1]}"
        await message.author.edit(nick = change)
        await message.channel.send(f"{member.mention}\n\n{original[0].lstrip('〚')} <:F_TKK_0055:1244216521098526761> {message.content}")

async def setup(bot):
    await bot.add_cog(ChangeTitle(bot))