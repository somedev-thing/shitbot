import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

# Setup Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

# Initialize Bot
class ServerBuilderBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None
        )

    async def setup_hook(self):
        # Load cogs dynamically
        for filename in os.listdir('./bot/cogs'):
            if filename.endswith('.py'):
                await self.load_extension(f'bot.cogs.{filename[:-3]}')
        
        # Sync slash commands
        await self.tree.sync()
        print(f"Synced slash commands for {self.user}")

    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

bot = ServerBuilderBot()

if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN")
    if not token or token == "your_bot_token_here":
        print("Error: DISCORD_TOKEN is not set correctly in your .env file.")
        print("Please check the README.md for instructions.")
        exit(1)
    
    bot.run(token)
