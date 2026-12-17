import discord, datetime, json
from discord.ext import commands
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class EventCommute(commands.Cog):
    def __init__(self, bot):
        self.dir = f"{config.Log_Dir}/Commute/Event.json"
        
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.privileged_role_id = {
            "이벤트진행" : 1068165877587001355,   # <@&˗ˋ🖤◝。소 담 한 과 일>
            "이벤트관리" : 1079434271736991786    # <@&˖ ࣪✧🫐〻블 루 베 리꒷>
        }
    
    @commands.command(name = "타이머초기화")
    async def event_record_reset(self, ctx):
        privileged_role = self.guild.get_role(self.privileged_role_id["이벤트관리"])
        if ctx.author.top_role < privileged_role:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        try:
            with open(self.dir, 'r+') as log:
                data = json.load(log)
            channel_id = data["channel"]
        except FileNotFoundError:
            channel_id = 1178618015261130803
        
        data = {"channel" : channel_id}
        with open(self.dir, 'w+') as dmp:
            json.dump(data, dmp, indent=4)
        await ctx.send("타이머 초기화 완료")
    
    @commands.command(name = "순위확인")
    async def event_rank(self, ctx, year, month, day, hour, minute, second):
        privileged_role = self.guild.get_role(self.privileged_role_id["이벤트관리"])
        if ctx.author.top_role < privileged_role:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        try:
            with open(self.dir, 'r+') as log:
                data = json.load(log)
        except FileNotFoundError:
            await ctx.send("이벤트 기록 없음")
            return
        
        result = dict()
        for raw_member_id in data:
            if raw_member_id == "channel":
                continue
            
            try:
                member = await self.guild.fetch_member(int(raw_member_id))
            except discord.NotFound:
                continue
            
            if data[raw_member_id][0]:
                data[raw_member_id][0] = False
                data[raw_member_id][-1][1] = f"{year}:{month}:{day}:{hour}:{minute}:{second}"
                
            total = datetime.timedelta()
            
            for time in data[raw_member_id]:
                if time:
                    total += datetime.datetime.strptime(time[1], '%Y:%m:%d:%H:%M:%S') - datetime.datetime.strptime(time[0], '%Y:%m:%d:%H:%M:%S')
            result[raw_member_id] = int(total.total_seconds())
    
        ranking = list(reversed(sorted(list(result), key = lambda x : result[x])))
        
        
        chunk_size = 10
        chunks = [ranking[i:i + chunk_size] for i in range(0, len(ranking), chunk_size)]

        await ctx.send("__**이벤트 전체 랭킹**__")
        for chunk in chunks:
            fin_result = ""
            for index, member_id in enumerate(chunk, start=1 + chunks.index(chunk) * chunk_size):
                fin_result += f"\n{index}. <@{member_id}> : {result[member_id] // 3600}시간 {result[member_id] % 3600 // 60}분"
            await ctx.send(fin_result)
    
    @commands.command(name = "이벤트채널변경")
    async def change_channel(self, ctx, channel : discord.TextChannel):
        privileged_role = self.guild.get_role(self.privileged_role_id["이벤트관리"])
        if ctx.author.top_role < privileged_role:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        try:
            with open(self.dir, 'r+') as log:
                data = json.load(log)
            data["channel"] = channel.id
        except FileNotFoundError:
            data = {"channel" : channel.id}
            
        with open(self.dir, 'w+') as dmp:
            json.dump(data, dmp, indent=4)
        await ctx.send(f"이벤트 채널 설정됨 : {channel.mention}")
    
    @commands.command(name = '타이머시작')
    async def event_start_work(self, ctx):
        d=datetime.datetime.now(tz=utc)
        try:
            with open(self.dir, 'r+') as log:
                data=json.load(log)
        except FileNotFoundError:
            await ctx.send("이벤트 진행중이 아닙니다")
            return
        
        if ctx.channel.id != data["channel"]:
            await ctx.send(f'<#{data["channel"]}> 채널을 이용해주세요!')
            return
        
        if str(ctx.author.id) in data:
            if data[str(ctx.author.id)][0]:
                await ctx.send('이미 시간을 재는 중입니다!')
                return
            else:
                data[str(ctx.author.id)][0] = True
                data[str(ctx.author.id)].append([d.strftime('%Y:%m:%d:%H:%M:%S'), None])
        else:
            data[ctx.author.id] = [True, [d.strftime('%Y:%m:%d:%H:%M:%S'), None]]
        
        with open(self.dir, 'w+') as dmp:
            json.dump(data, dmp, indent=4)
        await ctx.send('%s / %s 활동 시작'%(ctx.author.mention, d.strftime('%H:%M:%S')))

    @commands.command(name='타이머종료')
    async def event_finish_work(self, ctx):
        d=datetime.datetime.now(tz=utc)
        try:
            with open(self.dir, 'r+') as log:
                data=json.load(log)
        except FileNotFoundError:
            await ctx.send("이벤트 진행중이 아닙니다")
            return
        
        if ctx.channel.id != data["channel"]:
            await ctx.send(f'<#{data["channel"]}> 채널을 이용해주세요!')
            return
        
        if (not (str(ctx.author.id) in data)) or (not data[str(ctx.author.id)][0]):
            await ctx.send('아직 활동을 시작하지 않았어요!')
            return
        
        data[str(ctx.author.id)][0] = False
        data[str(ctx.author.id)][-1][1] = d.strftime('%Y:%m:%d:%H:%M:%S')
        with open(self.dir, 'w') as dmp:
            json.dump(data, dmp, indent=4)
        await ctx.send(f"{ctx.author.mention} / {d.strftime('%H:%M:%S')} 활동 종료")

    @commands.command(name='타이머삭제')
    async def event_delete_work(self, ctx, member : discord.Member, *, reason):
        privileged_role = self.guild.get_role(self.privileged_role_id["이벤트진행"])
        if ctx.author.top_role < privileged_role:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        try:
            with open(self.dir, 'r') as log:
                data=json.load(log)
        except FileNotFoundError:
            await ctx.send("이벤트 진행중이 아닙니다")
            return
        
        if (not (str(member.id) in data)) or (not data[str(member.id)][0]):
            await ctx.send("활동중인 멤버가 아닙니다")
            return
        
        channel = await self.guild.fetch_channel(data["channel"])
        
        data[str(member.id)][0] = False
        del data[str(member.id)][-1]
        with open(self.dir, 'w') as dmp:
            json.dump(data, dmp, indent=4)
            
        await channel.send(f"{member.mention} 이벤트 시간 미인정\n사유 : `{reason}`\n\n담당자 : {ctx.author.mention}")
    
    @commands.command(name='이벤트출근확인')
    async def event_check_work(self, ctx):
        privileged_role = self.guild.get_role(self.privileged_role_id["이벤트진행"])
        if ctx.author.top_role < privileged_role:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        try:
            with open(self.dir, 'r') as log:
                data=json.load(log)
        except FileNotFoundError:
            await ctx.send("이벤트 진행중이 아닙니다.")
            return
        
        member_list = ""
        for member_id in data:
            if member_id == "channel" or not data[member_id][0]:
                continue
            try:
                member = await ctx.guild.fetch_member(int(member_id))
            except:
                continue
            
            member_list += f"{(member.nick if member.nick else member.name)}\n"
        
        await ctx.send(member_list if member_list else "출근중인 사람이 없습니다")
    
    @commands.command(name = '시간확인')
    async def current(self, ctx):
        d = datetime.datetime.now(tz = utc)
        id = str(ctx.author.id)
        await ctx.author.create_dm()
        try:
            with open(self.dir, 'r') as log:
                data = json.load(log)
        except FileNotFoundError:
            await ctx.send('시간을 채우고 다시 찾아주세요!')
            return
        if id not in data:
            await ctx.send('시간을 채우고 다시 찾아주세요!')
            return
        
        if data[id][0]:
            data[id][0] = False
            data[id][-1][1] = d.strftime('%Y:%m:%d:%H:%M:%S')
        total = datetime.timedelta()
        for time in data[id]:
            if time:
                total += datetime.datetime.strptime(time[1], '%Y:%m:%d:%H:%M:%S') - datetime.datetime.strptime(time[0], '%Y:%m:%d:%H:%M:%S')
        sec = int(total.total_seconds())
        
        if sec:
            await ctx.send(f"{ctx.author.mention} / 지금까지 {sec // 3600}시간 {sec % 3600 // 60}분 채웠습니다")
        else:
            await ctx.send('시간을 채우고 다시 찾아주세요!')

async def setup(bot):
    await bot.add_cog(EventCommute(bot))