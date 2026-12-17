import discord, asyncio
from discord.ext import commands
import config

class ReactionRoles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild = self.bot.get_guild(config.Guild_ID)
        self.channel = 1094424788971298866
        
        self.reaction_table = {
            '❤️' : 1068112768290525266,
            '🧡' : 1068698831937605672,
            '💛' : 1068698899528814642,
            '💚' : 1094177773079248896,
            '🩵' : 1068699593891663963,
            '💙' : 1068699477038333983,
            '💜' : 1118558097414295682,
            '🖤' : 1291558079069946000,
            '🩷' : 1068699631028031518,
            '🌏' : 1068105497653284874
        }
    
    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload):
        if payload.channel_id != self.channel:
            return
        role = self.guild.get_role(self.reaction_table[payload.emoji.name])
        await payload.member.add_roles(role)
    
    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload):
        if payload.channel_id != self.channel:
            return
        member = await self.guild.fetch_member(payload.user_id)
        role = self.guild.get_role(self.reaction_table[payload.emoji.name])
        await member.remove_roles(role)

async def setup(bot):
    await bot.add_cog(ReactionRoles(bot))