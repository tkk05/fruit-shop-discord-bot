import discord, datetime
from discord.ext import commands
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))

class ChangeNickname(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.coconut = 1193468769960480828      # <@&˖ ࣪✧🥥〻코 코 넛꒷>
        self.blueberry = 1079434271736991786    # <@&˖ ࣪✧🫐〻블 루 베 리꒷>
        self.lime = 1265505123560591432         # <@&˖ ࣪✧🍋‍🟩〻라 임꒷>
        
        self.no_cooltime = [
            1081422578184364064,    # <@&⊹🐬꒱𓂃아 쿠 아 마 린 ꒷>
            1081423052212023398,    # <@&⊹🎈꒱𓂃루 비 ꒷>
            1081422359443021926,    # <@&⊹🌴꒱𓂃에 메 랄 드 ꒷>
            1081423419125534750,    # <@&⊹💎꒱𓂃다 이 아 몬 드 ꒷>
            1125813070518829117,    # <@&⊹🦋꒱𓂃크 리 스 탈 ꒷>
            1125813943424782387,    # <@&⊹🎀꒱𓂃스 피 넬 ꒷>
            1125817161244475412,    # <@&⊹🪞꒱𓂃문 스 톤 ꒷>
            1068165877587001355     # <@&꒷🖤 . 소 담 한 과 일 ₊✧>
        ]
        self.free_nickname = [
            1125813943424782387,    # <@&⊹🎀꒱𓂃스 피 넬 ꒷>
            1125817161244475412,    # <@&⊹🪞꒱𓂃문 스 톤 ꒷>
        ]
        
        self.change_nick = 1068074161102139413  # <#✿．💧，별명변경>

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.channel.id != self.change_nick:
            return
        
        member = message.author
        if member.bot:
            return
        
        if member.get_role(self.coconut):
            original = message.author.nick
            await member.edit(nick=f'{message.content}')
            await message.channel.send(f"{member.mention}\n\n{original} <:F_TKK_0055:1244216521098526761> {message.content}")
            return
        
        if member.get_role(self.blueberry):
            original = message.author.nick[2:]
            await member.edit(nick=f'# {message.content}')
            await message.channel.send(f"{member.mention}\n\n{original} <:F_TKK_0055:1244216521098526761> {message.content}")
            return
        
        if member.get_role(self.lime):
            original = message.author.nick[2:]
            await member.edit(nick=f'& {message.content}')
            await message.channel.send(f"{member.mention}\n\n{original} <:F_TKK_0055:1244216521098526761> {message.content}")
            return
        
        for cooltime_check in self.no_cooltime:
            if message.author.get_role(cooltime_check):
                break
        else:
            async for context in message.channel.history(after = datetime.datetime.now(tz = utc) - datetime.timedelta(days = 1)):
                if context.author != self.bot.user:
                    continue
                if message.author in context.mentions:
                    await message.channel.send("닉네임은 24시간마다 변경할 수 있습니다.")
                    return

        for nickname_check in self.free_nickname:
            if message.author.get_role(nickname_check):
                break
        else:
            if not config.nickname_check(message.content):
                await message.channel.send("닉네임 변경 양식을 확인해주세요.")
                return
        
        original = message.author.nick.split('〛')
        change = f"{original[0]}〛{message.content}"
        await message.author.edit(nick = change)
        await message.channel.send(f"{member.mention}\n\n{original[1]} <:F_TKK_0055:1244216521098526761> {message.content}")

async def setup(bot):
    await bot.add_cog(ChangeNickname(bot))