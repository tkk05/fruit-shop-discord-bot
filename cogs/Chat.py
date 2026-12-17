import discord
from discord.ext import commands, tasks
import config
import random, datetime, json

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Chat(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Chat"
        
        self.moderator = 1067756076033912879    # <@&꒷🖤 . 과 일 들 ₊✧>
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
        
        self.active_users = set()
        
        self.experience_check.start()
        self.task_check.start()
    
    @commands.Cog.listener()
    async def on_message(self, message):
        try:
            if not message.author.get_role(self.moderator):
                return
        except AttributeError:
            return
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
        try:
            with open(f"{self.dir}/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            chat = {team_id : f"<@&{team_id}> __**채팅 실적**__" for team_id in self.task_check_table}
            for member_id in data:
                try:
                    member=await self.guild.fetch_member(int(member_id))
                except discord.NotFound:
                    continue
                
                for team_id in self.task_check_table:
                    if member.get_role(team_id):
                        chat[team_id]+=f"\n\n{member.mention} {data[member_id]}"
            for team_id in chat:
                channel=self.guild.get_channel(self.task_check_table[team_id])
                await channel.send(chat[team_id])
        except FileNotFoundError:
            pass

async def setup(bot):
    await bot.add_cog(Chat(bot))