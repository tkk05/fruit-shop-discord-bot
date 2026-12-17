import discord, datetime, json
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class MentionLog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.flower = 1067756076033912874   # <@&˚₊ 🌸 ꒱꒱ 서 버 원 ꒷>
        self.newface = 1067756076033912875  # <@&˚₊ 🌱 ꒱꒱ 뉴 페 이 스 ꒷>
        self.seed = 1067816607226802277     # <@&씨앗>
        
        self.flower_tag = 1068532086224457818   # <#╭📝꒷₊﹒서버유저_멘션기록>
        self.newface_tag = 1081505527655309382  # <#﹕🍐꒷₊﹒뉴페멘션>
        self.seed_tag = 1089158884972830840     # <#﹕🍎꒷₊﹒씨앗멘션>
        
        self.dir = f"{config.Log_Dir}/Mention"
        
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

    @commands.Cog.listener()
    async def on_message(self, message):
        role_id_list = [role.id for role in message.role_mentions]
        
        if not role_id_list:
            return
        
        user = message.author.mention
        time = datetime.datetime.now(tz = utc)
        channel = message.channel.mention
        dir_list = []
        
        if self.flower in role_id_list:
            dir_list.append(f"{self.dir}/Member/{time.strftime('%Y_%m_%d')}.json")
            await self.bot.get_channel(self.flower_tag).send(f"{user} / {time.strftime('%H:%M:%S')} / {channel}")
        if self.newface in role_id_list:
            dir_list.append(f"{self.dir}/Newface/{time.strftime('%Y_%m_%d')}.json")
            await self.bot.get_channel(self.newface_tag).send(f"{user} / {time.strftime('%H:%M:%S')} / {channel}")
        if self.seed in role_id_list:
            await self.bot.get_channel(self.seed_tag).send(f"{user} / {time.strftime('%H:%M:%S')} / {channel}")
        
        
        id = str(message.author.id)
        for dir in dir_list:
            try:
                with open(dir, 'r') as log:
                    data=json.load(log)
                try:
                    data[id]+=1
                except KeyError:
                    data[id] = 1
                with open(dir, 'w') as dmp:
                    json.dump(data, dmp, indent=4)
            except FileNotFoundError:
                data = {id : 1}
                with open(dir, 'w+') as dmp:
                    json.dump(data, dmp, indent=4)

    @tasks.loop(time = times)
    async def task_check(self):
        pear = 1068107769384812555  # <@&˗ˋ🍐◝。배>
        
        d=datetime.datetime.now(tz = utc)-datetime.timedelta(hours=1)
        
        dir = f'{self.dir}/Newface/{d.strftime("%Y_%m_%d")}.json'
        mention = f"__**<@&{pear}> 뉴페멘션 실적**__"
        
        try:
            with open(dir, 'r') as log:
                data = json.load(log)
            for member_id in data:
                try:
                    member = await self.guild.fetch_member(int(member_id))
                except:
                    continue
                
                mention += f"\n\n{member.mention} {data[member_id]}회"
            
            channel = await self.guild.fetch_channel(self.task_check_table[pear])
            
            await channel.send(mention)
            with open(dir, 'w') as dmp:
                json.dump(data, dmp, indent=4)
        except FileNotFoundError:
            pass
        
        if d.isoweekday() == 7:
            total = {}
            for day in range(7):
                try:
                    with open(f'{self.dir}/Member/{(d-datetime.timedelta(days=day)).strftime("%Y_%m_%d")}.json', 'r') as log:
                        data = json.load(log)
                except FileNotFoundError:
                    continue
                
                for member_id in data:
                    try:
                        total[int(member_id)] += data[member_id]
                    except KeyError:
                        total[int(member_id)] = data[member_id]
                        
            mention = {team_id : f"<@&{team_id}> __**서버유저 멘션 실적**__" for team_id in self.task_check_table}
            for member_id in total:
                try:
                    member = await self.guild.fetch_member(member_id)
                except discord.NotFound:
                    continue
                
                for team_id in mention:
                    if not member.get_role(team_id):
                        continue
                    
                    mention[team_id] += f"\n\n{member.mention} {total[member_id]}회"
            
            for team_id in mention:
                channel=self.guild.get_channel(self.task_check_table[team_id])
                await channel.send(mention[team_id])
                
async def setup(bot):
    await bot.add_cog(MentionLog(bot))