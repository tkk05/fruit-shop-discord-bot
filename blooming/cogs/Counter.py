import discord
from discord.ext import commands, tasks
import config

class Counter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.user_count = 100000000000000003
        self.voice_count = 100000000000000004
        self.personal_channel_category = 100000000000000005

        self.counter_start.start()
    
    @tasks.loop(minutes=10.0)
    async def counter_start(self):
        voice_count = 0
        user_count = len(self.guild.members)
        for channel in self.guild.voice_channels + self.guild.stage_channels:
            if channel.category_id == self.personal_channel_category:
                continue
            voice_count+=len(channel.members)
        
        await self.bot.get_channel(self.user_count).edit(name=f'블루밍: {user_count}명 *🩵')
        await self.bot.get_channel(self.voice_count).edit(name=f'활동중: {voice_count}명 *.💚')

async def setup(bot):
    await bot.add_cog(Counter(bot))