import discord, json
from discord.ext import commands
import config


class RoleConfig(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.guild = bot.get_guild(config.Guild_ID)
        self.moderator = 100000000000000006      # <@&𓂃 ࣪˖꼬마 정원사˖ ࣪𓂃>
        
        self.Blacklist_Roles = [
            100000000000000010    # <@&𓇢ฅ՞강아지풀՞ฅ𓇢>
        ]

    @commands.command(name='역할지급')
    async def add_role(self, ctx, member: discord.Member, role: discord.Role):
        moderator = self.guild.get_role(self.moderator)
        if ctx.author.top_role < moderator:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if role is None:
            await ctx.send("해당 역할을 찾을 수 없습니다.")
            return
        if ctx.author.top_role <= role:
            await ctx.send("해당 역할을 지급할 수 있는 권한이 없습니다.")
            return
        
        await member.add_roles(role)
        await ctx.send(f"{ctx.author.mention} / {member.mention} 님에게 `{role.name}` 역할을 지급했습니다.")

    @commands.command(name='역할제거')
    async def remove_role(self, ctx, member: discord.Member, role: discord.Role):
        moderator = self.guild.get_role(self.moderator)
        if ctx.author.top_role < moderator:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if role is None:
            await ctx.send("해당 역할을 찾을 수 없습니다.")
            return
        if ctx.author.top_role <= role:
            await ctx.send("해당 역할을 제거할 수 있는 권한이 없습니다.")
            return
        
        await member.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} / {member.mention} 님에게 `{role.name}` 역할을 제거했습니다.")

async def setup(bot):
    await bot.add_cog(RoleConfig(bot))