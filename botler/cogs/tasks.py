import discord
from discord.ext import commands
from entities import Task, Group, User


class Tasks(commands.Cog):
    
    def __init__(self,bot):
        self.bot = bot
        
    
    task = discord.SlashCommandGroup("task", "Messing around with tasks")
    
    @task.command()
    async def add(self,ctx):
        await ctx.respond('Task Added!')
        
    @task.command()
    async def remove(self,ctx,task_id):
        await ctx.respond(f'Task {task_id} removed!')
        
    @task.command()
    async def info(self,ctx,task_id):
        awat ctx.respond(f'Here is some information about the task! [there\'s nothing actually here yet]')
        
def setup(bot):
    bot.add_cog(Tasks(bot))