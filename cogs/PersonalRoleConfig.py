import discord, json
from discord.ext import commands
import config

class PersonalRoleConfig(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.guild = bot.get_guild(config.Guild_ID)
        self.perm = [
            1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
            1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
            1152958647773700217     # <@&˖ ࣪✧🐭〻찍 찍 이꒷>
        ]
        
        self.personal_role_config = 1085910474329182338 # <#✦﹗🦴．갠역넣고빼기>
        self.diamond = 1081423419125534750  # <@&⊹💎꒱𓂃다 이 아 몬 드 ꒷>
        
        self.log = f"{config.Log_Dir}/Role/Role.json"

    @commands.command(name = "역할수정")
    async def change_name(self, ctx, type, *, attr):
        with open(self.log, 'r') as log:
            data=json.load(log)
            
        if str(ctx.author.id) not in data:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        role = self.guild.get_role(data[str(ctx.author.id)])
        
        if type == "이름" : 
            before = role.name
            await role.edit(name = attr)
        elif type == "색깔":
            before = ''.join(list(map(lambda x : f"{hex(x)[2:] if len(hex(x)[2:]) == 2 else '0' + hex(x)[2:]}", role.color.to_rgb())))
            
            await role.edit(color = discord.Color(int(attr, 16)))
        else:
            await ctx.send("역할 수정에 실패했습니다.")
            return
        
        await ctx.send(f"{ctx.author.mention} / 수정 완료 `{before}` <:F_TKK_0055:1244216521098526761> `{attr}`")
    
    @commands.command(name = "갠역등록")
    async def role_register(self, ctx, member : discord.Member, role : discord.Role):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        with open(self.log, 'r') as log:
            data=json.load(log)
        
        if str(member.id) in data:
            await ctx.send("이미 개인역할이 등록되어있는 멤버입니다.")
            return
        
        data[member.id] = role.id
        with open(self.log, 'w') as dmp:
            json.dump(data, dmp, indent=4)
        
        await ctx.send(f"{member.mention} 님의 개인역할이 등록되었습니다 : {role.mention}")
    
    @commands.command(name = "갠역정리")
    async def role_delete(self, ctx):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        with open(self.log, 'r') as log:
            data=json.load(log)
            
        member_list = [member_id for member_id in data]
        for member_id in member_list:
            if not self.guild.get_role(data[member_id]):
                del data[member_id]
                await ctx.send(f"<@!{member_id}> 개인역할 등록 해제됨")
                
        with open(self.log, 'w') as dmp:
            json.dump(data, dmp, indent=4)
        
        await ctx.send("개인역할 정리 완료")
        
    @commands.command(name = "갠역조회")
    async def role_identify(self, ctx, member : discord.Member):
        with open(self.log, 'r') as log:
            data=json.load(log)
        try:
            role = self.guild.get_role(data[str(member.id)])
        except KeyError:
            await ctx.send("개인역할을 가지고 있지 않은 멤버입니다.")
        
        await ctx.send(f"{member.mention}님의 개인역할 : `{role.name}`")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author==self.bot.user:
            return
        if message.channel.id!=self.personal_role_config:
            return
        
        with open(self.log, 'r') as log:
            data=json.load(log)
            
        if len(message.mentions):
            member=message.mentions[0]
        else:
            try:
                member=await self.guild.fetch_member(int(message.content))
            except:
                await message.channel.send('해당하는 유저를 찾을 수 없습니다.')
                return
        role = self.guild.get_role(data[str(message.author.id)])
        if role in member.roles:
            await member.remove_roles(role)
            await message.channel.send(f"{message.author.mention} / {member.mention} 님에게 `{role.name}` 역할을 제거했습니다.")
        else:
            await member.add_roles(role)
            await message.channel.send(f"{message.author.mention} / {member.mention} 님에게 `{role.name}` 역할을 지급했습니다.")

async def setup(bot):
    await bot.add_cog(PersonalRoleConfig(bot))