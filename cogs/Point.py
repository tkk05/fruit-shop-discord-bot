import discord, datetime, json
from discord.ext import commands
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Point(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.directory = f"{config.Log_Dir}/Point"
        self.point_channel_id = 1257713993938763847  # <#╰∿．📁．포인트기록>
        
        self.privileged_role_id = 1068165877587001355 # <@&✧、🖤：소 담 한 과 일 ˖ ˘>
        self.permission_id = [
            1068107786610802728,    # <@&✧、🍇：포 도 ˖ ˘>
            1235216908975079424     # <@&✧、🍊：귤 ˖ ˘>
        ]
    
    @commands.command(name = "포인트지급")
    async def add_point(self, ctx, member: discord.Member, amount: int, *, title):
        privileged_role = self.guild.get_role(self.privileged_role_id)
        if ctx.author.top_role < privileged_role and not any(ctx.author.get_role(role) for role in self.permission_id):
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        if amount <= 0:
            await ctx.send("포인트를 1 이상 지급해주세요")
            return
        
        d = datetime.date.today()
        directory = f"{self.directory}/{d.year}.json"
        try:
            with open(directory, "r") as log:
                data = json.load(log)
        except FileNotFoundError:
            data = dict()
            with open(directory, "w+") as log:
                json.dump(data, log, indent=4)
        
        member_id = str(member.id)
        
        if member_id in data:
            data[member_id] += amount
        else:
            data[member_id] = amount
        
        with open(directory, "w") as log:
            json.dump(data, log, indent=4)
            
        channel = await self.guild.fetch_channel(self.point_channel_id)
        date_format = d.strftime('%Y\. %m\. %d ')
        await channel.send(f"{member.mention}\n\n{date_format}{title}\n\n<:F_TKK_006:1244216521098526761> `{amount} Point 획득`\n\n<:F_TKK_006:1244216521098526761> `총 {data[member_id]} Point`\n\n담당자 : {ctx.author.mention}")
    
    @commands.command(name = "포인트사용")
    async def use_point(self, ctx, member: discord.Member, amount: int, *, title):
        privileged_role = self.guild.get_role(self.privileged_role_id)
        if ctx.author.top_role < privileged_role and not any(ctx.author.get_role(role) for role in self.permission_id):
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        if amount <= 0:
            await ctx.send("포인트를 1 이상 사용해주세요")
            return
        
        d = datetime.date.today()
        directory = f"{self.directory}/{d.year}.json"
        try:
            with open(directory, "r") as log:
                data = json.load(log)
        except FileNotFoundError:
            await ctx.send("잔여 포인트가 부족합니다")
            return
        
        member_id = str(member.id)
        if (member_id not in data) or (data[member_id] < amount):
            await ctx.send("잔여 포인트가 부족합니다")
            return
        data[member_id] -= amount
        with open(directory, "w") as log:
            json.dump(data, log, indent=4)
            
        channel = await self.guild.fetch_channel(self.point_channel_id)
        date_format = d.strftime('%Y\. %m\. %d ')
        await channel.send(f"{member.mention}\n\n{d.strftime(date_format)}{title}\n\n<:F_TKK_006:1244216521098526761> `{amount} Point 사용`\n\n<:F_TKK_006:1244216521098526761> `총 {data[member_id]} Point`\n\n담당자 : {ctx.author.mention}")
        
async def setup(bot):
    await bot.add_cog(Point(bot))