import discord, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class TaskCheck(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = self.bot.get_guild(config.Guild_ID)
        self.mod_id = 1067756076033912879   # <@&꒷🖤 . 과 일 들 ₊✧>


    @commands.command(name = '실적확인')
    async def current(self, ctx):
        if not ctx.author.get_role(self.mod_id):
            await ctx.send("해당 명령어를 사용할 권한이 없습니다.")
            return
        
        d = datetime.datetime.now(tz = utc)
        task = ''
        id = str(ctx.author.id)
        
        try:
            with open(f"{config.Log_Dir}/Voice/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            try:
                task += '보이스 : ' + str(data[id]) + '\n'
            except KeyError:
                pass
        except FileNotFoundError:
            pass
        
        try:
            with open(f"{config.Log_Dir}/Chat/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            try:
                task += '채팅 : ' + str(data[id]) + '\n'
            except KeyError:
                pass
        except FileNotFoundError:
            pass
        
        try:
            with open(f"{config.Log_Dir}/Commute/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            try:
                if data[id][0]:
                    data[id][0] = False
                    data[id][-1][1] = d.strftime('%H:%M:%S')
                total = datetime.timedelta()
                for time in data[id]:
                    if time:
                        total += datetime.datetime.strptime(time[1], '%H:%M:%S') - datetime.datetime.strptime(time[0], '%H:%M:%S')
                task += f'출퇴근 : {total.seconds//3600}시간 {total.seconds % 3600 // 60}분\n'
            except KeyError:
                pass
        except FileNotFoundError:
            pass
        
        flower = 0
        for day in range(d.isoweekday()):
            try:
                with open(f"{config.Log_Dir}/Mention/Member/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json") as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            try:
                flower += data[id]
            except KeyError:
                pass
        if flower:
            task += f"서버원 멘션 : {flower}회\n"
        
        try:
            with open(f"{config.Log_Dir}/Mention/Newface/{d.strftime('%Y_%m_%d')}.json") as log:
                data = json.load(log)
            task += f"뉴페이스 멘션 : {data[id]}회\n"
        except FileNotFoundError:
            pass
        except KeyError:
            pass
        
        warn = 0
        for day in range(d.isoweekday()):
            try:
                with open(f"{config.Log_Dir}/Warning/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json") as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            try:
                warn += data[id]
            except KeyError:
                pass
        if warn:
            task += f"경고 : {warn}회\n"
        
        info = 0
        for day in range(d.isoweekday()):
            try:
                with open(f"{config.Log_Dir}/Information/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json") as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            try:
                info += data[id]
            except KeyError:
                pass
        if info:
            task += f"안내 : {info}회\n"
        
        invite = 0
        for day in range(d.isoweekday()):
            try:
                with open(f"{config.Log_Dir}/Invites/{(d-datetime.timedelta(days=day)).strftime('%Y_%m_%d')}.json") as log:
                    data = json.load(log)
            except FileNotFoundError:
                continue
            try:
                invite += data[id]
            except KeyError:
                pass
        if invite:
            task += f"초대 : {invite}회\n"
            
        await ctx.author.create_dm()
        if task:
            await ctx.author.dm_channel.send(task)
        else:
            await ctx.author.dm_channel.send('실적 아직 안채움') 
        await ctx.send(ctx.author.mention + ' / 개인 디엠을 확인해주세요!')

async def setup(bot):
    await bot.add_cog(TaskCheck(bot))