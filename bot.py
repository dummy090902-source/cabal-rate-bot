import os
import discord
from discord.ext import commands
from discord.ext.commands import CommandOnCooldown

TOKEN = os.getenv("TOKEN")  # Token from Railway environment variable
COMMAND_CHANNEL_ID = int(os.getenv("COMMAND_CHANNEL_ID"))  # Channel ID from Railway

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")

# Auto-delete non-!rate messages in the rate channel
@bot.event
async def on_message(message):
    if message.channel.id == COMMAND_CHANNEL_ID:
        if not message.content.startswith("!rate") and not message.author.bot:
            await message.delete()
            return
    await bot.process_commands(message)

@bot.command()
@commands.cooldown(1, 60, commands.BucketType.user)  # 60 sec cooldown
async def rate(ctx):
    if ctx.channel.id != COMMAND_CHANNEL_ID:
        return

    await ctx.message.delete()

    try:
        await ctx.author.send(
            "**💱 Current USD to PHP exchange rate:** 56.20\n"
            "**💰 Cabal Cash conversion:** 1 USD = 100 CC\n"
            "**📄 Donation Form:** https://yourgoogleformlink\n\n"
            "If you have issues:\n"
            "- Incorrect donation info\n"
            "- Missing Cabal Cash\n"
            "- Any donation-related concerns\n\n"
            "Please open a ticket in the donation support channel. **Do NOT DM staff.**"
        )
    except discord.Forbidden:
        await ctx.send(f"{ctx.author.mention} ❌ Please enable DMs so I can send you the rates.")

@rate.error
async def rate_error(ctx, error):
    if isinstance(error, CommandOnCooldown):
        await ctx.message.delete()
        await ctx.send(f"{ctx.author.mention} ⏳ Please wait {int(error.retry_after)}s before using `!rate` again.", delete_after=5)

bot.run(TOKEN)
