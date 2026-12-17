import discord
from discord.ext import commands
import config
import json

class MakeVoiceChannel(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
        self.dir = f"{config.Log_Dir}/VoiceChannel/VoiceChannel.json"
        
        self.guild = bot.get_guild(config.Guild_ID)
        
        self.voice_channel = 100000000000000031    # <#｡˚. 𖥨 정원 생성>
        self.game_channel = 100000000000000032    # <#𓂃❧ 오락실 생성>
        self.afk_channel = 100000000000000033      # <#.⋆☽⁺ 잠수실>
    
    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if before.channel == after.channel:
            return
        
        with open(self.dir, 'r+') as log:
            data=json.load(log)
            
        if after.channel:
            if after.channel.id == self.voice_channel:
                permission = discord.PermissionOverwrite(manage_channels = True)
                channel = await after.channel.category.create_voice_channel(f"{member.display_name} 님의 채널", overwrites = {member : permission})
                await member.edit(voice_channel = channel)
                data.append(channel.id)
                with open(self.dir, 'w') as log:
                    json.dump(data, log, indent=4)
            if after.channel.id == self.game_channel:
                permission = discord.PermissionOverwrite(manage_channels = True)
                channel = await after.channel.category.create_voice_channel(f"{member.display_name} 님의 게임 채널", overwrites = {member : permission})
                await member.edit(voice_channel = channel)
                data.append(channel.id)
                with open(self.dir, 'w') as log:
                    json.dump(data, log, indent=4)
            if after.channel.id == self.afk_channel:
                channel = await after.channel.category.create_voice_channel(f"{member.display_name} 님의 잠수 채널", user_limit = 1)
                await member.edit(voice_channel = channel)
                data.append(channel.id)
                with open(self.dir, 'w') as log:
                    json.dump(data, log, indent=4)
                    
        if before.channel:
            if before.channel.id in data:
                if len(before.channel.members) == 0:
                    await before.channel.delete()
                    data.remove(before.channel.id)
                    with open(self.dir, 'w') as log:
                        json.dump(data, log, indent=4)
        
        
async def setup(bot):
    await bot.add_cog(MakeVoiceChannel(bot))