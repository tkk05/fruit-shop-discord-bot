import discord, random, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Chat(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Chat"
        
        self.active_users = set()
        
        self.experience_check.start()
        self.task_check.start()
    
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        self.active_users.add(str(message.author.id))
    
    @tasks.loop(minutes=1)
    async def experience_check(self):
        
        d = datetime.datetime.now()
        dir = f"{self.dir}/{d.strftime('%Y_%m_%d')}.json"
        
        try:
            with open(dir, 'r') as log:
                data = json.load(log)
        except FileNotFoundError:
            data={}
            with open(dir, 'w+') as log:
                json.dump(data, log, indent=4)
        
        for user_id in list(self.active_users):
            point = random.randint(5, 15)
            try:
                data[user_id]+=point
            except KeyError:
                data[user_id]=point
                
        with open(dir, 'w+') as log:
            json.dump(data, log, indent=4)
            
        self.active_users.clear()
    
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
                        
            mention = {team_id : f"<@&{team_id}> __**채팅 실적**__" for team_id in config.TaskCheck}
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
    await bot.add_cog(Chat(bot))