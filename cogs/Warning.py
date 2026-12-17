import discord
from discord.ext import commands, tasks
import config
import datetime, json

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Warning(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.perm = [
            1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
            1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
            1152958647773700217,    # <@&˖ ࣪✧🐭〻찍 찍 이꒷>
            1193468769960480828,    # <@&˖ ࣪✧🥥〻코 코 넛꒷>
            1068107701852315698     # <@&･ﾟ🍋 ⊱ 레 몬 ꒦>
        ]
        self.upper_perm = [
            1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
            1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
            1152958647773700217,    # <@&˖ ࣪✧🐭〻찍 찍 이꒷>
            1193468769960480828     # <@&˖ ࣪✧🥥〻코 코 넛꒷>
        ]
        
        self.warning = [
            None,
            1068106086852345906,    # <#·｡꒰ 🚫 ꒱ 경고 1회  ͙>
            1068106108679487548,    # <#·｡꒰ 🚫 ꒱ 경고 2회  ͙>
            1068106129651027998,    # <#·｡꒰ 🚫 ꒱ 경고 3회  ͙>
            1068119554661818380     # <#·｡꒰ 🚫 ꒱ 경고 4회  ͙>
        ]
        
        self.lemon = 1068107701852315698                # <@&･ﾟ🍋 ⊱ 레 몬 ꒦>
        self.task_check_channel = 1067985136089563157   # <#﹕🍋꒷₊﹒실적체크>
        
        self.warn_channel = 1067756078521131010 # <#❥．🌼꒱﹑제재>
        self.ban_channel = 1069676311573954620  # <#﹕🍋꒷₊﹒차단사유>
        
        self.dir = f"{config.Log_Dir}/Warning"
        
        self.task_check.start()

    @commands.command(name='경고')
    async def warn(self, ctx, member: discord.Member, count: int, *, reason):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if count < 1:
            await ctx.send("최소 1개 이상의 경고를 지급해주세요.")
            return
        
        ban = count > 4
        
        for i in range(1, 5):
            if member.get_role(self.warning[i]):
                role = ctx.guild.get_role(self.warning[i])
                await member.remove_roles(role)
                count+=i
                break
        else:
            i=0
        
        if count < 5:
            await member.add_roles(self.guild.get_role(self.warning[count]))
        else:
            await member.timeout(datetime.timedelta(days=7))
            ban_channel = await self.guild.fetch_channel(self.ban_channel)
            await ban_channel.send(f'{member.mention} {member.id}\n{reason if ban else "경고 5회 누적"}\n\n담당자 : {ctx.author.mention}')
            
        warn_channel = await self.guild.fetch_channel(self.warn_channel)
        await warn_channel.send(f'{member.mention}\n<:F_TKK_0055:1244216521098526761> {reason}\n<:F_TKK_0055:1244216521098526761> 경고 {count-i}회\n<:F_TKK_0055:1244216521098526761> {f"누적 경고 {count}회" if count<5 else "서버차단"}\n\n담당자 : {ctx.author.mention}')
        
        d = datetime.datetime.now(tz=utc)
        dir = f'{self.dir}/{d.strftime("%Y_%m_%d")}.json'
        id = str(ctx.author.id)
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            try:
                data[id]+=1
            except KeyError:
                data[id]=1
            with open(dir, 'w') as dmp:
                json.dump(data, dmp, indent=4)
        except FileNotFoundError:
            data={id : 1}
            with open(dir, 'w+') as dmp:
                json.dump(data, dmp, indent=4)
    
    @commands.command(name='경고차감')
    async def remove_warn(self, ctx, member: discord.Member, count: int, *, reason):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if count < 1:
            await ctx.send("최소 1개 이상의 경고를 차감해주세요.")
            return
        
        for i in range(1, 5):
            if member.get_role(self.warning[i]):
                role = ctx.guild.get_role(self.warning[i])
                await member.remove_roles(role)
                current = i
                break
        else:
            current = 0
        if (current - count) > 0:
            await member.add_roles(self.guild.get_role(self.warning[current - count]))
        
        warn_channel = await self.guild.fetch_channel(self.warn_channel)
        await warn_channel.send(f'{member.mention}\n<:F_TKK_0055:1244216521098526761> {reason}\n<:F_TKK_0055:1244216521098526761> 경고 차감 {count}회\n<:F_TKK_0055:1244216521098526761> {f"누적 경고 {current - count}회" if (current - count)>0 else "누적 경고 없음"}\n\n담당자 : {ctx.author.mention}')
        
    
    @tasks.loop(time=times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        if d.isoweekday() != 7:
            return
        
        warn = f'\n\n__**<@&{self.lemon}> 경고 실적**__'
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
            warn +='\n\n'+member.mention+' '+str(total[member_id])
        channel = await self.guild.fetch_channel(self.task_check_channel)
        await channel.send(warn)

async def setup(bot):
    await bot.add_cog(Warning(bot))