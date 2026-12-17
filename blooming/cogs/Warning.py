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
        
        self.security = 100000000000000036         # <@&ʚ・신고할게있어요!・ɞ>
        self.administrator = 100000000000000007    # <@&༺ ॱ˚ঌ세계수໒˚ॱ ༻>
        
        self.warning = [
            None,
            100000000000000037,
            100000000000000038,
            100000000000000039
        ]
        
        self.task_check_channel = config.TaskCheck[self.security]
        
        self.warn_channel = 100000000000000040 # <#보안팀-경고내역>
        self.ban_channel = 100000000000000041  # <#차단내역>
        
        self.dir = f"{config.Log_Dir}/Warning"
        
        self.task_check.start()

    @commands.command(name='경고')
    async def warn(self, ctx, member: discord.Member, count: int, *, reason):
        administrator = self.guild.get_role(self.administrator)
        if ctx.author.top_role < administrator and not ctx.author.get_role(self.security):
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if count < 1:
            await ctx.send("최소 1개 이상의 경고를 지급해주세요.")
            return
        
        ban = count > 3
        
        for i in range(1, 4):
            if member.get_role(self.warning[i]):
                role = ctx.guild.get_role(self.warning[i])
                await member.remove_roles(role)
                count += i
                break
        else:
            i = 0
        
        if count < 4:
            await member.add_roles(self.guild.get_role(self.warning[count]))
        else:
            await member.timeout(datetime.timedelta(days=7))
            ban_channel = await self.guild.fetch_channel(self.ban_channel)
            await ban_channel.send(f'{member.mention} {member.id}\n{reason if ban else "경고 4회 누적"}\n\n담당자 : {ctx.author.mention}')
            
        warn_channel = await self.guild.fetch_channel(self.warn_channel)
        await warn_channel.send(f'>>> {member.mention}\n<a:6_9_3_HNA:100000000000000002> {reason}\n<a:6_9_3_HNA:100000000000000002> 경고 {count-i}회\n<a:6_9_3_HNA:100000000000000002> {f"누적 경고 {count}회" if count < 4 else "서버차단"}\n\n담당자 : {ctx.author.mention}')
        
        d = datetime.datetime.now(tz=utc)
        dir = f'{self.dir}/{d.strftime("%Y_%m_%d")}.json'
        id = str(ctx.author.id)
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            try:
                data[id] += 1
            except KeyError:
                data[id] = 1
            with open(dir, 'w') as dmp:
                json.dump(data, dmp, indent=4)
        except FileNotFoundError:
            data={id : 1}
            with open(dir, 'w+') as dmp:
                json.dump(data, dmp, indent=4)
                
    
    @tasks.loop(time=times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc) - datetime.timedelta(hours=1)
        if d.isoweekday() != 7:
            return
        
        warn = f'\n\n__**<@&{self.security}> 경고 실적**__'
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
                member = await self.guild.fetch_member(member_id)
            except:
                continue
            warn += f"\n\n{member.mention} {total[member_id]}"
        channel = await self.guild.fetch_channel(self.task_check_channel)
        await channel.send(warn)

async def setup(bot):
    await bot.add_cog(Warning(bot))