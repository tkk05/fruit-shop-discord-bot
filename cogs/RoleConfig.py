import discord, json
from discord.ext import commands
import config


class RoleConfig(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.guild = bot.get_guild(config.Guild_ID)
        self.perm = [
            1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
            1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
            1152958647773700217,    # <@&˖ ࣪✧🐭〻찍 찍 이꒷>
            1067756076033912879     # <@&꒷🖤 . 과 일 들 ₊✧>
        ]
        
        self.diamond = 1081423419125534750  # <@&⊹💎꒱𓂃다 이 아 몬 드 ꒷>
        
        self.Blacklist_Roles = [
            1067756076033912874,    # <@&˚₊ 🌸 ꒱꒱ 서 버 원 ꒷>
            1067756076033912878     # <@&˗ˋ🦋◝。직 원>
        ]
        
        self.role_select = [
            1068480978340823081,
            1068481507896864838,
            1068481532471279627,
            1068481556471095366,
            1077610530061172859,
            1150115863807152168,
            1150116556710355025,
            1255868154974830602
        ]
        
        self.log = f"{config.Log_Dir}/Role/Role.json"
        
    @commands.command(name='역할멤버')
    async def role_members(self, ctx, role: discord.Role):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            with open(self.log, 'r') as log:
                data=json.load(log)
            if str(ctx.author.id) not in data:
                await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
                return
        
        if role is None:
            await ctx.send("해당 역할을 찾을 수 없습니다.")
            return
        
        members = list(map(lambda x : x.mention, role.members))
        if not members:
            await ctx.send("해당 역할을 가진 멤버가 없습니다.")
            return
        
        chunk_size = 50
        chunks = [members[i:i + chunk_size] for i in range(0, len(members), chunk_size)]
        
        await ctx.send(f"`{role.name}` 역할을 가진 멤버 (총 {len(members)}명) :")
        suppress_notification = discord.AllowedMentions.none()
        for chunk in chunks:
            await ctx.send(" ".join(chunk), allowed_mentions = suppress_notification)

    @commands.command(name='역할지급')
    async def add_role(self, ctx, member: discord.Member, role: discord.Role):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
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
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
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
    
    @commands.command(name = "역선권지급")
    async def add_role_s(self, ctx, member : discord.Member, amount : int):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if amount < 1:
            await ctx.send("최소 1개 이상의 역선권을 지급해주세요.")
            return
        common_state = True
        
        state = 0
        index = 0
        while index<8:
            if member.get_role(self.role_select[index]):
                state += 2**index
                await member.remove_roles(self.guild.get_role(self.role_select[index]))
            index += 1
        state += amount
        
        if state > 255:
            await ctx.send("보유 가능한 역선권 개수를 초과하였습니다.")
            common_state = False
            state -= amount
        
        index = 0
        while state:
            if state%2:
                await member.add_roles(self.guild.get_role(self.role_select[index]))
                state-=1
            state//=2
            index+=1
        if common_state:
            await ctx.send(f"{ctx.author.mention} / {member.mention} 님에게 역선권 {amount}개를 지급하였습니다.")
        
    @commands.command(name = "역선권제거")
    async def remove_role_s(self, ctx, member : discord.Member, amount : int):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        if amount < 1:
            await ctx.send("최소 1개 이상의 역선권을 제거해주세요.")
            return
        
        common_state = True
        state = 0
        index = 0
        while index<8:
            if member.get_role(self.role_select[index]):
                state += 2**index
                await member.remove_roles(self.guild.get_role(self.role_select[index]))
            index += 1
        state -= amount
        
        if state < 0:
            await ctx.send("보유한 역선권보다 더 많이 제거할 수 없습니다.")
            common_state = False
            state += amount
        
        index = 0
        while state:
            if state%2:
                await member.add_roles(self.guild.get_role(self.role_select[index]))
                state-=1
            state//=2
            index+=1
        
        if common_state:
            await ctx.send(f"{ctx.author.mention} / {member.mention} 님에게 역선권 {amount}개를 제거하였습니다.")

async def setup(bot):
    await bot.add_cog(RoleConfig(bot))