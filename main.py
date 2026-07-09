import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import random
import webserver

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    text1 = "smile-dog"
    text2 = "smile_dog"
    text3 = "smile dog"
    text4 = "creepypasta"

    if (text1 in message.content.lower()) | (text2 in message.content.lower()) | (text3 in message.content.lower()) | (text4 in message.content.lower()):
        await message.delete()
        await message.channel.send(f"{message.author.mention} - bad kitty >:(")

    await bot.process_commands(message)

# !hello
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

# !fart
@bot.command()
async def fart(ctx):
    responses = ["POOF", "PFFFFFFFT", "toot", "brb shit my pants"]
    randomResponse = responses[random.randint(0, len(responses)-1)]
    await ctx.reply(randomResponse)

# !flip
@bot.command()
async def flip(ctx):
    responses = ["heads", "tails"]
    randomResponse = responses[random.randint(0, len(responses)-1)]
    await ctx.reply(randomResponse)

webserver.keep_alive()
bot.run(token)