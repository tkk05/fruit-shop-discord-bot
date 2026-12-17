import discord, datetime
from discord.ext import commands
import config


class MemberInOut(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = self.bot.get_guild(config.Guild_ID)
        
        self.bot_role = 1067756076033912878             # <@&꒷🦋 . 직 원 ₊✦>
        self.unconfirmed_role = 1067816607226802277     # <@&씨앗>
        
        self.member_join = 1067756078013616168          # <#˗ˋ✧﹕🍃﹒𝙃𝙞：⩩>
        self.member_quit = 1067756078013616169          # <#⩩﹒🍂：𝘽𝙮𝙚：✧ˊ˗>
        

    @commands.Cog.listener()
    async def on_member_join(self, member):
        if member.guild != self.guild:
            return
        
        d = datetime.datetime.now()
        channel = await self.guild.fetch_channel(self.member_join)
        if member.discriminator != '0':
            await channel.send(f":inbox_tray: `{member.name}#{member.discriminator}` / {member.mention} 님이 `{d.strftime('%Y-%m-%d %H:%M:%S')}`에 입장하였습니다.")
        else:
            await channel.send(f":inbox_tray: `{member.name}` / {member.mention} 님이 `{d.strftime('%Y-%m-%d %H:%M:%S')}`에 입장하였습니다.")
        
        role = self.guild.get_role(self.bot_role if member.bot else self.unconfirmed_role)
        await member.add_roles(role)
    
    @commands.Cog.listener()
    async def on_raw_member_remove(self, payload):
        if self.guild.id != payload.guild_id:
            return
        
        d = datetime.datetime.now()
        channel = await self.guild.fetch_channel(self.member_quit)
        if payload.user.discriminator != '0':
            await channel.send(f":outbox_tray: `{payload.user.name}#{payload.user.discriminator}` / {payload.user.mention} 님이 `{d.strftime('%Y-%m-%d %H:%M:%S')}`에 퇴장하였습니다.")
        else:
            await channel.send(f":outbox_tray: `{payload.user.name}` / {payload.user.mention} 님이 `{d.strftime('%Y-%m-%d %H:%M:%S')}`에 퇴장하였습니다.")
        
async def setup(bot):
    await bot.add_cog(MemberInOut(bot))