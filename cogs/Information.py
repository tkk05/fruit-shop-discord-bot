import discord
from discord.ext import commands, tasks
import config
import datetime, json

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Information(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Information"
        
        self.privileged_role_id = 1079434271736991786   # <@&˖ ࣪✧🫐〻블 루 베 리꒷>
        self.permission_id = 1068107728645529630        # <@&꒷🍎 . 사 과 ₊✧>
        
        self.team_leader = 1068165877587001355  # <@&꒷🖤 . 소 담 한 과 일 ₊✧>
        self.unconfirmed = 1067816607226802277  # <@&씨앗>
        self.basic = [
            1067756076033912875,    # <@&˚₊ 🌱 ꒱꒱ 뉴 페 이 스 ꒷>
            1067756076033912874     # <@&˚₊ 🌸 ꒱꒱ 서 버 원 ꒷>
        ]
        self.feature = {
            "여" : 1067967543043694622, # <@&˚₊ 💖 ꒱꒱ 여 자 ꒷>
            "남" : 1067967562677231619  # <@&˚₊ 💙 ꒱꒱ 남 자 ꒷>
        }
        self.information_log = 1067985385281568799      # <#﹕🍎꒷₊﹒뉴페기록>
        self.task_check_channel = 1067985410715832410   # <#﹕🍎꒷₊﹒실적체크>
        
        self.task_check.start()

    @commands.command(name='안내')
    async def info(self, ctx, member: discord.Member, age : int, gender, *, name):
        privileged_role = self.guild.get_role(self.privileged_role_id)
        if ctx.author.top_role < privileged_role and not ctx.author.get_role(self.permission_id):
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if not member.get_role(self.unconfirmed):
            await ctx.send("이미 인증된 멤버입니다.")
            return
        
        if not config.nickname_check(name):
            await ctx.send("닉네임 변경 양식을 확인해주세요.")
            return
        
        role_list = list(map(ctx.guild.get_role, self.basic))
        try:
            role_list.append(ctx.guild.get_role(self.feature[gender]))
        except:
            await ctx.send("안내 역할 지급에 실패했습니다.")
            return
        
        unconfirmed = self.guild.get_role(self.unconfirmed)
        await member.edit(nick=(f'〚 새싹 〛{name}'))
        await member.add_roles(*role_list)
        await member.remove_roles(unconfirmed)
        
        d = datetime.datetime.now(tz=utc)
        dir = f'{self.dir}/{d.strftime("%Y_%m_%d")}.json'
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            try:
                data[str(ctx.author.id)]+=1
            except KeyError:
                data[ctx.author.id]=1
            with open(dir, 'w') as dmp:
                json.dump(data, dmp, indent=4)
        except FileNotFoundError:
            data={ctx.author.id : 1}
            with open(dir, 'w+') as dmp:
                json.dump(data, dmp, indent=4)
        
        channel = await ctx.guild.fetch_channel(self.information_log)
        await channel.send(f"{ctx.author.mention} / {member.mention} / {age} / {gender}")
    
    @commands.command(name = "안내확인")
    async def info_check(self, ctx):
        for perm_check in self.perm[:-1]:
            if ctx.author.get_role(perm_check):
                break
        else:
            if not (ctx.author.get_role(self.perm[-1]) and ctx.author.get_role(self.team_leader)):
                await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
                return
        await ctx.author.create_dm()
        
        d = datetime.datetime.now(tz=utc)
        
        info = dict()
        for day in range(d.isoweekday()):
            try:
                with open(f"{self.dir}/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json") as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            
            for member_id, value in data.items():
                if member_id in info:
                    info[member_id] += value
                else:
                    info[member_id] = value
                    
        if not info:
            await ctx.author.dm_channel.send("아직 안내 실적을 채운 사람이 없습니다.")
        else:
            await ctx.author.dm_channel.send("\n".join([f"<@!{member_id}> : {value}회" for member_id, value in info.items()]))
        await ctx.send("개인 디엠을 확인해주세요!")
    
    @commands.command(name='환영')
    async def welcome(self, ctx, *, member):
        privileged_role = self.guild.get_role(self.privileged_role_id)
        if ctx.author.top_role < privileged_role and not ctx.author.get_role(self.permission_id):
            return
        
        await ctx.send(f"**જ ⁀ <a:Z_JIU_034:1248890748783427584>ˎˊ˗ 새로운 새싹이 자라났다 !  ଓ**\n\n**ε** {member} **з**님을 환영해 주세요 ** .ᐟ**\n\n ˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚ ˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚ ˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚\n\nꕤ ‧｡ 게임을 하고 싶은 분들은 <#1068100405629812736> 을 이용해 주세요\n\nꕤ ‧｡ 서버 적응이 필요하면 <@&1298955087913287731> 를 멘션해 주세요\n\nꕤ ‧｡ @here 과일가게에 오신 것을 환영합니다 <a:Z_JIU_005:1314588797668954172>\n\n˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚ ˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚ ˚ 𓂂₊𓈒  𓂂𓈒 ෆ ｡₊ ‧˚")

    @tasks.loop(time=times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        if d.isoweekday() != 7:
            return
        info = '\n\n__**<@&1068107728645529630> 안내 실적**__'
        total = {}
        for day in range(7):
            try:
                with open(f"{self.dir}/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json", 'r') as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            
            for member_id in data:
                try:
                    total[int(member_id)] += data[member_id]
                except KeyError:
                    total[int(member_id)] = data[member_id]
                    
        for member_id in total:
            try:
                member=await self.guild.fetch_member(member_id)
            except:
                continue
            info += f"\n\n{member.mention} {total[member_id]}"
        channel = await self.guild.fetch_channel(self.task_check_channel)
        await channel.send(info)
        
async def setup(bot):
    await bot.add_cog(Information(bot))