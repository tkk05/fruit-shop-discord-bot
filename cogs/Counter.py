import discord
from discord.ext import commands, tasks
import config

class Counter(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.all_count = 1082599547265622136
        self.member_count = 1082599997402529832
        self.bot_count = 1082600227288121384
        self.voice_count = 1083967824067829810

        self.counter_start.start()
    
    @tasks.loop(minutes=10.0)
    async def counter_start(self):
        user_count = bot_count = voice_count = 0
        for member in self.guild.members:
            if member.bot:
                bot_count+=1
            else:
                user_count+=1
        for i in self.guild.voice_channels + self.guild.stage_channels:
            voice_count+=len(i.members)
        
        await self.bot.get_channel(self.all_count).edit(name=f'˖⊹💗｡◜전체인원 : {user_count+bot_count}◞')
        await self.bot.get_channel(self.member_count).edit(name=f'˖⊹🌸｡◜순수인원 : {user_count}◞')
        await self.bot.get_channel(self.bot_count).edit(name=f'˖⊹🎧｡◜통방인원 : {voice_count}◞')
        await self.bot.get_channel(self.bot_count).edit(name=f'˖⊹🦋｡◜직원 : {bot_count}◞')

async def setup(bot):
    await bot.add_cog(Counter(bot))