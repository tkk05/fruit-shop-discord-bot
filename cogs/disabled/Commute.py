import discord, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Commute(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.log = f"{config.Log_Dir}/Commute"
        
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.perm = {
            "출퇴근" : [
                1067756076075847698,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
                1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
                1152958647773700217,    # <@&˖ ࣪✧🐭〻실 험 쥐꒷>
                1067756076033912879     # <@&˗ˋ🖤◝。과 일 들>
            ],
            "출퇴근관리" : [
                1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
                1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
                1152958647773700217,    # <@&˖ ࣪✧🐭〻실 험 쥐꒷>
                1193468769960480828,    # <@&˖ ࣪✧🥥〻코 코 넛꒷>
                1079434271736991786,    # <@&˖ ࣪✧🫐〻블 루 베 리꒷>
                1265505123560591432,    # <@&˖ ࣪✧🍋‍🟩〻라 임꒷>
                1068165877587001355     # <@&˗ˋ🖤◝。소 담 한 과 일>
            ]
        }
        
        self.task_check_table = {
            1079434271736991786 : 1079437297591783585,  # <@&˖ ࣪✧🫐〻블 루 베 리꒷> : <#﹕💬꒷₊﹒부관리자_채팅방>
            1265505123560591432 : 1265952476960391228,  # <@&˖ ࣪✧🍋‍🟩〻라 임꒷>    : <#﹕💬꒷₊﹒부서총괄_채팅방>
            1068107701852315698 : 1067985136089563157,  # <@&˗ˋ🍋◝。레 몬>        : <#﹕🍋꒷₊﹒실적체크>
            1068107728645529630 : 1067985410715832410,  # <@&˗ˋ🍎◝。사 과>        : <#﹕🍎꒷₊﹒실적체크>
            1068107746324525156 : 1067985637443113071,  # <@&˗ˋ🍒◝。체 리>        : <#﹕🍒꒷₊﹒실적체크>
            1068107769384812555 : 1067985899218018344,  # <@&˗ˋ🍐◝。배>           : <#﹕🍐꒷₊﹒실적체크>
            1068107786610802728 : 1067986062225440788,  # <@&˗ˋ🍇◝。포 도>        : <#﹕🍇꒷₊﹒실적체크>
            1235216908975079424 : 1235391154158309396   # <@&˗ˋ🍊◝。귤>           : <#﹕🍊꒷₊﹒실적체크>
        }
        
        self.task_check.start()

    @commands.command(name = '출근')
    async def start_work(self, ctx):
        for perm_check in self.perm["출퇴근"]:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        id = str(ctx.author.id)
        d=datetime.datetime.now(tz=utc)
        dir = f"{self.log}/{d.strftime('%Y_%m_%d')}.json"
        time = d.strftime("%H:%M:%S")
        try:
            with open(dir, 'r+') as log:
                data=json.load(log)
            if id in data:
                if data[id][0]:
                    await ctx.send("이미 출근중입니다.")
                    return
                data[id][0] = True
                data[id].append([time, None])
            else:
                data[id] = [True, [time, None]]
            with open(dir, 'w') as log:
                json.dump(data, log, indent=4)
        except FileNotFoundError:
            with open(dir, 'w+') as log:
                json.dump({id : [True, [time,None]]}, log, indent=4)
        await ctx.send(f"{ctx.author.mention} / {time} 출근")
        
        
    @commands.command(name='퇴근')
    async def finish_work(self, ctx):
        for perm_check in self.perm["출퇴근"]:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        id = str(ctx.author.id)
        d=datetime.datetime.now(tz=utc)
        dir = f"{self.log}/{d.strftime('%Y_%m_%d')}.json"
        
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            if id not in data:
                raise FileNotFoundError
            if not data[id][0]:
                raise FileNotFoundError

        except FileNotFoundError:
            await ctx.send("출근중이 아닙니다.")
            return
        
        time = d.strftime("%H:%M:%S")
        
        data[id][0] = False
        data[id][-1][1] = time
        with open(dir, 'w') as log:
            json.dump(data, log, indent=4)
        
        await ctx.send(f"{ctx.author.mention} / {time} 퇴근")

    @commands.command(name='출근삭제')
    async def delete_work(self, ctx, member : discord.Member, *, reason):
        for perm_check in self.perm["출퇴근관리"]:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        id = str(member.id)
        d=datetime.datetime.now(tz=utc)
        dir = f"{self.log}/{d.strftime('%Y_%m_%d')}.json"
        
        try:
            with open(dir, 'r') as log:
                data = json.load(log)
            if id not in data:
                raise FileNotFoundError
            if not data[id][0]:
                raise FileNotFoundError
        except FileNotFoundError:
            await ctx.send("출근중이 아닙니다.")
            return

        data[id][0] = False
        del data[id][-1]
        
        with open(dir, 'w') as log:
            json.dump(data, log, indent=4)
            
        await ctx.send(f"{ctx.author.mention} / {member.mention} 출근 삭제\n사유 : {reason}")
    
    @commands.command(name='출근확인')
    async def check_work(self, ctx):
        for perm_check in self.perm["출퇴근관리"]:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        d=datetime.datetime.now(tz=utc)
        dir = f"{self.log}/{d.strftime('%Y_%m_%d')}.json"
        try:
            with open(dir, 'r') as log:
                data = json.load(log)
        except FileNotFoundError:
            await ctx.send("출근중인 사람이 없습니다.")
            return
        
        text = ""
        for member_id in data:
            if data[member_id][0]:
                try:
                    member = await self.guild.fetch_member(int(member_id))
                except:
                    continue
                text += f"{member.nick if member.nick else member.name}\n"
        if not text:
            await ctx.send("출근중인 사람이 없습니다.")
            return
        else:
            await ctx.send(text)

    @tasks.loop(time=times)
    async def task_check(self):
        d = datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        dir = f"{self.log}/{d.strftime('%Y_%m_%d')}.json"
        try:
            with open(dir, 'r') as log:
                data = json.load(log)
        except FileNotFoundError:
            return
        commute = {team_id : f"<@&{team_id}> __**출퇴근 실적**__" for team_id in self.task_check_table}
        
        for member_id in data:
            
            try:
                member = await self.guild.fetch_member(int(member_id))
            except discord.NotFound:
                continue
            
            if data[member_id][0]:
                data[member_id][0] = False
                data[member_id][-1][1] = '23:59:59'
            
            for team_id in commute:
                if not member.get_role(team_id):
                    continue
                total = datetime.timedelta()
                for time in data[member_id]:
                    if time:
                        total += datetime.datetime.strptime(time[1], '%H:%M:%S') - datetime.datetime.strptime(time[0], '%H:%M:%S')
                commute[team_id] += f'\n\n{member.mention} {total.seconds//3600}시간 {total.seconds % 3600 // 60}분'

        for team_id in commute:
            channel=self.guild.get_channel(self.task_check_table[team_id])
            await channel.send(commute[team_id])
        with open(dir, 'w') as dmp:
            json.dump(data, dmp, indent=4)

async def setup(bot):
    await bot.add_cog(Commute(bot))