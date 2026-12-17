import discord, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Invites(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Invites"
        
        self.cherry = 1068107746324525156                # <@&꒷🍒 . 체 리 ₊✧>
        self.task_check_channel = 1067985637443113071    # <#﹕🍒꒷₊﹒실적체크>
        
        self.invite_log = 1067756077476753408   # <#│📋：초대로그>
        
        self.task_check.start()

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.channel.id != self.invite_log:
            return
        
        d=datetime.datetime.now(tz = utc)
        dir = f'{self.dir}/{d.strftime("%Y_%m_%d")}.json'
        for member in message.mentions:
            if not member.get_role(self.cherry):
                continue
            
            try:
                with open(dir, 'r') as log:
                    data = json.load(log)
            except FileNotFoundError:
                data={}
            
            try:
                data[str(member.id)]+=1
            except KeyError:
                data[str(member.id)]=1
            
            with open(dir, 'w+') as log:
                json.dump(data, log, indent=4)
    
    @tasks.loop(time=times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        if d.isoweekday() != 7:
            return
        
        invites = '\n\n__**<@&1068107746324525156> 초대 실적**__'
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
            invites += f"\n\n{member.mention} {total[member_id]}"
        channel = await self.guild.fetch_channel(self.task_check_channel)
        await channel.send(invites)

async def setup(bot):
    await bot.add_cog(Invites(bot))