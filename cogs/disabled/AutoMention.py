import discord, datetime
from discord.ext import commands, tasks
import config

times = [
    datetime.time(),
    datetime.time(hour=8),
    datetime.time(hour=20)
]

class AutoMention(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.send_message.start()
        
        self.dicoall = 1068078016560893972  # <#╰∿．🆙．디코올>

    @tasks.loop(time=times)
    async def send_message(self):
        channel = await self.bot.fetch_channel(self.dicoall)
        await channel.send("<@&1067756076033912874>\n\n다들 **/추천** 한 번씩 부탁드려요")

async def setup(bot):
    await bot.add_cog(AutoMention(bot))