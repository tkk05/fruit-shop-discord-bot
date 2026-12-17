import discord, datetime, json
from discord.ext import commands
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Sticker(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Sticker/sticker.json"
        
        self.sticker_channel_id = 100000000000000035  # <#ଈܤ・📜〡스티커로그>
        self.administrator = 100000000000000006     # <@&𓂃 ࣪˖꼬마 정원사˖ ࣪𓂃>
    

    @commands.command(name = "스티커지급")
    async def add_sticker(self, ctx, member: discord.Member, amount: int, *, title):
        administrator = self.guild.get_role(self.administrator)
        if ctx.author.top_role < administrator:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return

        if amount <= 0:
            await ctx.send("스티커를 1개 이상 지급해주세요")
            return
        
        try:
            with open(self.dir, "r") as log:
                data = json.load(log)
        except FileNotFoundError:
            data = dict()
            with open(self.dir, "w+") as log:
                json.dump(data, log, indent=4)
        member_id = str(member.id)
        

        if member_id in data:
            data[member_id] += amount

        else:
            data[member_id] = amount
        

        with open(self.dir, "w") as log:
            json.dump(data, log, indent=4)
            
        d = datetime.date.today()
        channel = await self.guild.fetch_channel(self.sticker_channel_id)
        date_format = d.strftime('%Y\. %m\. %d ')

        await channel.send(f"𝑩𝒍𝒐𝒐𝒎𝒊𝒏𝒈 \n이용 내역 영수증\n────────────────────\n이용자    {member.mention}\n\n\n일시    {d.strftime(date_format)}\n────────────────────\n→ 스티커 지급  {amount}개\n→ 총 보유  {data[member_id]}개\n────────────────────\n담당자    {ctx.author.mention}\n────────────────────")
    

    @commands.command(name = "스티커사용")
    async def use_sticker(self, ctx, member: discord.Member, amount: int, *, title):
        administrator = self.guild.get_role(self.administrator)
        if ctx.author.top_role < administrator:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return

        if amount <= 0:
            await ctx.send("스티커를 1개 이상 사용해주세요")
            return
        
        try:
            with open(self.dir, "r") as log:
                data = json.load(log)
        except FileNotFoundError:
            await ctx.send("잔여 스티커가 부족합니다")
            return

        member_id = str(member.id)
        if (member_id not in data) or (data[member_id] < amount):
            await ctx.send("잔여 스티커가 부족합니다")
            return

        data[member_id] -= amount
        with open(self.dir, "w") as log:
            json.dump(data, log, indent=4)
            
        d = datetime.date.today()
        channel = await self.guild.fetch_channel(self.sticker_channel_id)
        date_format = d.strftime('%Y\. %m\. %d ')
        await channel.send(f"𝑩𝒍𝒐𝒐𝒎𝒊𝒏𝒈 \n이용 내역 영수증\n────────────────────\n이용자    {member.mention}\n\n\n일시    {d.strftime(date_format)}\n────────────────────\n→ 스티커 사용  {amount}개\n→ 총 보유  {data[member_id]}개\n────────────────────\n담당자    {ctx.author.mention}\n────────────────────")
    
    @commands.command(name = "보유스티커")
    async def sticker_check(self, ctx):
        with open(self.dir, "r") as log:
            data = json.load(log)
        
        member_id = str(ctx.author.id)
        if member_id not in data:
            await ctx.send(f"{ctx.author.mention}님의 보유 스티커 : 0개")
        else:
            await ctx.send(f"{ctx.author.mention}님의 보유 스티커 : {data[member_id]}개")

async def setup(bot):
    await bot.add_cog(Sticker(bot))