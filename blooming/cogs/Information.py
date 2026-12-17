import discord
from discord.ext import commands, tasks
import config
import datetime, json

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Information(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.dir = f"{config.Log_Dir}/Information"
        
        self.information = 100000000000000006      # <@&𓂃 ࣪˖꼬마 정원사˖ ࣪𓂃>
        self.administrator = 100000000000000007    # <@&༺ ॱ˚ঌ세계수໒˚ॱ ༻>
        
        self.unconfirmed = 100000000000000008      # <@&미인증>
        self.basic = [
            100000000000000009,    # <@&𓇢૮₍ 토끼풀 ₎ა𓇢>
            100000000000000010,     # <@&𓇢ฅ՞강아지풀՞ฅ𓇢>
            100000000000000011,
            100000000000000012,
            100000000000000013,
            100000000000000014,
            100000000000000015,
            100000000000000016,
            100000000000000017,
            100000000000000018
        ]
        self.feature = {
            "여" : 100000000000000019,     # <@&여>
            "남" : 100000000000000020,     # <@&남>
            "성인" : 100000000000000021,   # <@&성인>
            "미자" : 100000000000000022    # <@&미자>
        }
        self.information_log = 100000000000000023      # <#뉴페기록>
        self.newbie_channel = 100000000000000024       # <#˖☘-ָ࣪속닥속닥-토끼풀밭🍀>
        self.task_check_channel = 100000000000000025   # <#안내실적>
        
        self.task_check.start()

    @commands.command(name='안내')
    async def info(self, ctx, member: discord.Member, age : int, gender, name, *, path):
        administrator = self.guild.get_role(self.administrator)
        if ctx.author.top_role < administrator and not ctx.author.get_role(self.information):
            await ctx.send("해당 명령어를 사용할 수 있는 권한이 없습니다.")
            return
        
        if not member.get_role(self.unconfirmed):
            await ctx.send("이미 인증된 멤버입니다.")
            return
        
        if not config.nickname_check(name):
            await ctx.send("닉네임 변경 양식을 확인해주세요.")
            return
        
        role_list = list(map(self.guild.get_role, self.basic))
        try:
            role_list.append(self.guild.get_role(self.feature[gender]))
            role_list.append(self.guild.get_role(self.feature["성인" if age > 19 else "미자"]))
        except:
            await ctx.send("안내 역할 지급에 실패했습니다.")
            return
        
        unconfirmed = self.guild.get_role(self.unconfirmed)
        await member.edit(nick=(f'꒰ა 🐰 ໒꒱  {name}'))
        await member.add_roles(*role_list)
        await member.remove_roles(unconfirmed)
        
        d = datetime.datetime.now(tz=utc)
        dir = f'{self.dir}/{d.strftime("%Y_%m_%d")}.json'
        try:
            with open(dir, 'r') as log:
                data=json.load(log)
            try:
                data[str(ctx.author.id)] += 1
            except KeyError:
                data[ctx.author.id] = 1
            with open(dir, 'w') as log:
                json.dump(data, log, indent=4)
        except FileNotFoundError:
            data={ctx.author.id : 1}
            with open(dir, 'w+') as log:
                json.dump(data, log, indent=4)
        
        log_channel = await self.guild.fetch_channel(self.information_log)
        newbie_channel = await self.guild.fetch_channel(self.newbie_channel)
        await log_channel.send(f"{ctx.author.mention} / {member.mention} / {age} / {gender} / {path}")
        await newbie_channel.send(f"<a:3_2_4_HNA:100000000000000026> 𝑩𝒍𝒐𝒐𝒎𝒊𝒏𝒈 초대장 <a:3_2_4_HNA:100000000000000026>\n\n> {member.mention} 님을 블루밍으로 초대합니다\n\n︶︶︶ ⊹ ︶︶︶    ︶︶︶ ⊹ ︶︶︶\n\n╭・<#100000000000000027> 채널\n╰・안전하고 즐거운 활동을 위해 꼭! 먼저 읽어주세요.\n\n╭・<#100000000000000028>\n╰・게임 역할과 특별 역할을 선택해주세요!")
    
    @tasks.loop(time=times)
    async def task_check(self):
        d=datetime.datetime.now(tz = utc) - datetime.timedelta(hours=1)
        if d.isoweekday() != 7:
            return
        info = f'\n\n__**<@&{self.information}> 안내 실적**__'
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
            info += f"\n\n{member.mention} : {total[member_id]}회"
        channel = await self.guild.fetch_channel(self.task_check_channel)
        await channel.send(info)
        
async def setup(bot):
    await bot.add_cog(Information(bot))