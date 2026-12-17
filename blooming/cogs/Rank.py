import discord, datetime, json, math
from discord.ext import commands, tasks
import config

utc = datetime.timezone(datetime.timedelta(hours = 9))
times = [datetime.time(tzinfo=utc)]

class Rank(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = bot.get_guild(config.Guild_ID)
        self.rank_channel = 100000000000000034 # <#메모>
        
        self.task.start()
    
    @commands.command(name="rank")
    async def rank(self, ctx):
        d = datetime.datetime.now(tz=utc)
        user_id = str(ctx.author.id)

        result = f"{ctx.author.mention}\n"

        # Voice
        try:
            with open(f"{config.Log_Dir}/Voice/{d.strftime('%Y_%m_%d')}.json", "r") as log:
                today_voice = json.load(log)

            with open(f"{config.Log_Dir}/Voice/Total.json", "r") as log:
                total_voice = json.load(log)

            voice_point = int(total_voice.get(user_id, 0)) + int(today_voice.get(user_id, 0))

            voice_level = math.floor(math.sqrt(voice_point / 70))
            voice_next = 70 * (voice_level + 1) ** 2
            voice_remain = voice_next - voice_point

            result += (
                "\n__**Voice**__"
                f"\nLv. {voice_level}"
                f"\n{voice_point}pt"
                f"\nNext Lv. : {voice_remain}pt"
            )

        except FileNotFoundError:
            result += "\nVoice : 0pt"

        # Chat
        try:
            with open(f"{config.Log_Dir}/Chat/{d.strftime('%Y_%m_%d')}.json", "r") as log:
                today_chat = json.load(log)

            with open(f"{config.Log_Dir}/Chat/Total.json", "r") as log:
                total_chat = json.load(log)

            chat_point = int(total_chat.get(user_id, 0)) + int(today_chat.get(user_id, 0))

            chat_level = math.floor(math.sqrt(chat_point / 35))
            chat_next = 35 * (chat_level + 1) ** 2
            chat_remain = chat_next - chat_point

            result += (
                "\n\n__**Chat**__"
                f"\nLv. {chat_level}"
                f"\n{chat_point}pt"
                f"\nNext Lv. : {chat_remain}pt"
            )

        except FileNotFoundError:
            result += "\nChat : 0pt"

        await ctx.send(result)
    
    @tasks.loop(time = times)
    async def task(self):
        d = datetime.datetime.now(tz = utc)
        rank = True if d.day == 1 else False
        d -= datetime.timedelta(hours = 1)
        
        try:
            with open(f"{config.Log_Dir}/Voice/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            with open(f"{config.Log_Dir}/Voice/Total.json", 'r') as log:
                total = json.load(log)
            for user_id in data:
                try:
                    total[user_id] += data[user_id]
                except KeyError:
                    total[user_id] = data[user_id]
            with open(f"{config.Log_Dir}/Voice/Total.json", "w+") as log:
                json.dump(total, log, indent = 4)
        except FileNotFoundError:
            print("FNFE at Rank(voice)")
        
        try:
            with open(f"{config.Log_Dir}/Chat/{d.strftime('%Y_%m_%d')}.json", 'r') as log:
                data = json.load(log)
            with open(f"{config.Log_Dir}/Chat/Total.json", 'r') as log:
                total = json.load(log)
            for user_id in data:
                try:
                    total[user_id] += data[user_id]
                except KeyError:
                    total[user_id] = data[user_id]
            with open(f"{config.Log_Dir}/Chat/Total.json", "w+") as log:
                json.dump(total, log, indent = 4)
        except FileNotFoundError:
            print("FNFE at Rank(Chat)")
            
        if rank:
            total = dict()
            channel = await self.guild.fetch_channel(self.rank_channel)
            for day in range(d.day):
                try:
                    with open(f"{config.Log_Dir}/Voice/{(d - datetime.timedelta(days = day)).strftime("%Y_%m_%d")}.json", 'r') as log:
                        data = json.load(log)
                    for user_id in data:
                        try:
                            total[user_id] += data[user_id]
                        except KeyError:
                            total[user_id] = data[user_id]
                except FileNotFoundError:
                    continue
            
            ranking = list(reversed(sorted(list(total), key = lambda x : total[x])))
            chunk_size = 15
            chunks = [ranking[i:i + chunk_size] for i in range(0, len(ranking), chunk_size)]
            await channel.send(f"__**{d.month}월 보이스 랭킹**__")
            for chunk in chunks:
                fin_result = ""
                for index, member_id in enumerate(chunk, start = 1 + chunks.index(chunk) * chunk_size):
                    fin_result += f"\n{index}. <@{member_id}> : {total[member_id]}"
                await channel.send(fin_result)

            total = dict()
            for day in range(d.day):
                try:
                    with open(f"{config.Log_Dir}/Chat/{(d - datetime.timedelta(days = day)).strftime("%Y_%m_%d")}.json", 'r') as log:
                        data = json.load(log)
                    for user_id in data:
                        try:
                            total[user_id] += data[user_id]
                        except KeyError:
                            total[user_id] = data[user_id]
                except FileNotFoundError:
                    continue
            ranking = list(reversed(sorted(list(total), key = lambda x : total[x])))
            chunks = [ranking[i:i + chunk_size] for i in range(0, len(ranking), chunk_size)]
            await channel.send(f"__**{d.month}월 채팅 랭킹**__")
            for chunk in chunks:
                fin_result = ""
                for index, member_id in enumerate(chunk, start = 1 + chunks.index(chunk) * chunk_size):
                    fin_result += f"\n{index}. <@{member_id}> : {total[member_id]}"
                await channel.send(fin_result)

async def setup(bot):
    await bot.add_cog(Rank(bot))