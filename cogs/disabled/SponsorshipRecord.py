import discord
from discord.ext import commands
import config, json

class SponsorshipRecord(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.perm = [
            1177622604207628408,    # <@&˖ ࣪✧🍓〻건 물 주꒷>
            1067756076075847697,    # <@&˖ ࣪✧👑〻사 장꒷>
            1152958647773700217     # <@&˖ ࣪✧🐭〻찍 찍 이꒷>
        ]
        
        self.log = "/home/container/Logs/Sponsorship/record.json"
        self.record_channel = 1081561347747237908

    @commands.command(name = "입금")
    async def money_in(self, ctx, member : discord.Member, amount : int):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        with open(self.log, 'r') as log:
            data=json.load(log)
        try:
            data[str(member.id)]+=amount
        except KeyError:
            data[str(member.id)]=amount
        with open(self.log, 'w') as dmp:
            json.dump(data, dmp, indent=4)
        total = 0
        for key in data:
            if key == "used":
                continue
            total += data[key]
        channel = await ctx.guild.fetch_channel(self.record_channel)
        await channel.send(f"{member.mention}\n{amount:,}원 후원 감사합니다!\n\n누적 금액 : {data[str(member.id)]:,}원\n총 후원 금액 : {total:,}원\n잔액 : {total - data['used']:,}원")
    
    @commands.command(name = "출금")
    async def money_out(self, ctx, amount : int, *, reason):
        for perm_check in self.perm:
            if ctx.author.get_role(perm_check):
                break
        else:
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        with open(self.log, 'r') as log:
            data=json.load(log)
        data["used"] += amount
        with open(self.log, 'w') as dmp:
            json.dump(data, dmp, indent=4)
        total = 0
        for key in data:
            if key == "used":
                total -= data[key]
            else:
                total += data[key]
        channel = await ctx.guild.fetch_channel(self.record_channel)
        await channel.send(f"**[ {reason} ]**\n\n\- {amount:,}원\n잔액 : {total:,}원")
    
    @commands.command(name = "후원확인")
    async def money_check(self, ctx):
        with open(self.log, 'r') as log:
            data = json.load(log)
        try:
            await ctx.send(f"{ctx.author.mention} / {data[str(ctx.author.id)]:,}원")
        except KeyError:
            await ctx.send("아직 후원을 하지 않았습니다!")
        
    @commands.command(name = "후원순위")
    async def hall_of_frame(self, ctx):
        with open(self.log, 'r') as log:
            data = json.load(log)
        rank = sorted(list(data), key=lambda x : data[x], reverse=True)
        count = 0
        result = "__**[ 명예의 전당 ]**__\n\n"
        for member_id in rank:
            try:
                member = await ctx.guild.fetch_member(member_id)
            except:
                continue
            if data[str(member.id)] < 100000:
                break
            result += f"\{member.nick} : {data[str(member.id)]:,}원\n\n"
            count += 1
        await ctx.send(result)
        
async def setup(bot):
    await bot.add_cog(SponsorshipRecord(bot))