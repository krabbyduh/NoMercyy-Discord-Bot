import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("DISCORD_TOKEN")
print("TOKEN =", token)

# INTENTS
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  

# BOT SETUP 
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# WELCOME 
@bot.event
async def on_member_join(member):
    RULES_ID = 1447514603322867791
    PUBLIC_ID = 1447514603322867788
    APPLY_ID = 1447514604312723545    
    IGN_ID = 1469961689746243717      

    channel = bot.get_channel(PUBLIC_ID)

    if channel:
        await channel.send(
            f"👋 **Welcome {member.mention} to {member.guild.name}!**\n\n"
            f"📜 Read the rules in <#{RULES_ID}>\n"
            f"📝 To apply, head over to <#{APPLY_ID}>\n"
            f"🎮 Drop your **IGN** in <#{IGN_ID}> to get activated\n\n"
            f"Have fun and good luck 🔥"
        )
        
@bot.command()
async def ping(ctx):
    print("PING COMMAND CALLED")
    await ctx.send("Pong 🏓")

bot.run(token)