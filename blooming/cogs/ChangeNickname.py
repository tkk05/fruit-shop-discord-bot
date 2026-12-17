import discord, datetime, re
from discord.ext import commands
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))

class ChangeNickname(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.change_nick = 100000000000000001  # <#⊹⡠🧵〡닉네임변경>

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.channel.id != self.change_nick:
            return
        member = message.author
        if member.bot:
            return

        async for context in message.channel.history(after = datetime.datetime.now(tz=utc) - datetime.timedelta(days=1)):
            if context.author != self.bot.user:
                continue

            if member in context.mentions:
                await message.channel.send("닉네임은 24시간마다 변경할 수 있습니다.")
                return

        
        if not config.nickname_check(message.content):
            await message.channel.send("닉네임 변경 양식을 확인해주세요.")
            return

        current_nick = member.nick

        if current_nick is None:
            await message.channel.send("현재 닉네임을 확인할 수 없습니다.")
            return

        title = None
        old_nickname = None

        for i in range(len(current_nick) - 1, -1, -1):
            char = current_nick[i]

            if not ('가' <= char <= '힣') and char != ' ':
                candidate = current_nick[i + 1:]

                if config.nickname_check(candidate):
                    title = current_nick[:i + 1]
                    old_nickname = candidate
                    break

        if title is None:
            await message.channel.send("현재 닉네임 형식을 확인할 수 없습니다.")
            return

        change = f"{title} {message.content}"
        await member.edit(nick=change)
        await message.channel.send(f"{member.mention}\n\n"f"{old_nickname.lstrip()} <a:6_9_3_HNA:100000000000000002> {message.content}")

async def setup(bot):
    await bot.add_cog(ChangeNickname(bot))