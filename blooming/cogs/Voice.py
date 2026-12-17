import discord, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Voice(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.dir = f"{config.Log_Dir}/Voice"
        
        self.guild=self.bot.get_guild(config.Guild_ID)
        
        self.voice_check.start()
        self.task_check.start()

    @tasks.loop(minutes = 5.0)
    async def voice_check(self):
        member_update = []
        for channel in self.guild.voice_channels + self.guild.stage_channels:
            for member in channel.members:
                member_update.append(member)
        
        d = datetime.datetime.now(tz = utc)
        dir = f"{self.dir}/{d.strftime('%Y_%m_%d')}.json"
        
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            for member in member_update:
                try:
                    data[str(member.id)] += 10
                except KeyError:
                    data[member.id] = 10
            with open(dir, 'w+') as log:
                json.dump(data, log, indent=4)
                
        except FileNotFoundError:
            data={}
            for member in member_update:
                data[member.id] = 10
            with open(dir, 'w+') as log:
                json.dump(data, log, indent=4)


    @tasks.loop(time = times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        total_dir = f"{self.dir}/total.json"
        with open(total_dir, 'r') as log:
            total_log = json.load(log)
        
        try:
            with open(f"{self.dir}/{d.strftime("%Y_%m_%d")}.json", 'r') as log:
                today_log = json.load(log)
            for member_id in today_log:
                if member_id in total_log:
                    total_log[member_id] += today_log[member_id]
                else:
                    total_log[member_id] = today_log[member_id]
        except FileNotFoundError:
            pass
        
        if d.isoweekday() == 7:
            total = {}
            for day in range(7):
                try:
                    with open(f'{self.dir}/{(d-datetime.timedelta(days=day)).strftime("%Y_%m_%d")}.json', 'r') as log:
                        data = json.load(log)
                except FileNotFoundError:
                    continue
                
                for member_id in data:
                    try:
                        total[int(member_id)] += data[member_id]
                    except KeyError:
                        total[int(member_id)] = data[member_id]
                        
            mention = {team_id : f"<@&{team_id}> __**보이스 실적**__" for team_id in config.TaskCheck}
            for member_id in total:
                try:
                    member = await self.guild.fetch_member(member_id)
                except discord.NotFound:
                    continue
                
                for team_id in mention:
                    if not member.get_role(team_id):
                        continue
                    
                    mention[team_id] += f"\n\n{member.mention} {total[member_id]}"
            
            for team_id in mention:
                channel=self.guild.get_channel(config.TaskCheck[team_id])
                await channel.send(mention[team_id])

async def setup(bot):
    await bot.add_cog(Voice(bot))