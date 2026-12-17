import discord
from discord.ext import commands
import config

class Event(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.perm = [
            1177622604207628408,    # <@&✧、🍓：건 물 주 ˖ ˘>
            1067756076075847697,    # <@&✧、👑：사 장 ˖ ˘>
            1152958647773700217,    # <@&✧、🐭：찍 찍 이 ˖ ˘>
            1193468769960480828     # <@&✧、🥥：코 코 넛 ˖ ˘>
        ]
        
        self.role_id = 1262765527844261938   # <@&〚 이벤트 참가자 〛>
    
    @commands.command(name = '참가역할지급')
    async def give_role(self, ctx):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        event_role = self.guild.get_role(self.role_id)
        
        member_list = []
        async for message in ctx.channel.history(limit = None):
            if message.author.mention in member_list:
                continue
            try:
                await message.author.add_roles(event_role)
            except:
                continue
            member_list.append(message.author.mention)
        await ctx.send(f"{', '.join([member for member in member_list])}\n\n총 {len(member_list)}명 역할 지급 완료")
    
    @commands.command(name = '참가역할제거')
    async def take_role(self, ctx):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        event_role = self.guild.get_role(self.role_id)
        
        member_list = event_role.members
        
        for member in member_list:
            await member.remove_roles(event_role)
        await ctx.send(', '.join([member.mention for member in member_list]) + f'\n\n총 {len(member_list)}명 역할 제거 완료')
async def setup(bot):
    await bot.add_cog(Event(bot))