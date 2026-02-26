import discord
from discord.ext import commands
import os
import logging
from dotenv import load_dotenv

# Setup Logging
logger = logging.getLogger('discord')
logger.setLevel(logging.INFO)
handler = logging.FileHandler(filename='bot.log', encoding='utf-8', mode='w')
handler.setFormatter(logging.Formatter('%(asctime)s:%(levelname)s:%(name)s: %(message)s'))
logger.addHandler(handler)

# Add console handler for important logs
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('%(asctime)s:%(levelname)s:%(message)s'))
logger.addHandler(console_handler)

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
        
        # Sync slash commands globally
        try:
            synced = await self.tree.sync()
            logger.info(f"Synced {len(synced)} command(s) globally for {self.user}")
        except Exception as e:
            logger.error(f"Failed to sync commands: {e}")

    async def on_ready(self):
        ascii_art = r"""
   _____  ____  _____  ________      __
  / ____|/ __ \|  __ \|  ____\ \    / /
 | (___ | |  | | |  | | |__   \ \  / / 
  \___ \| |  | | |  | |  __|   \ \/ /  
  ____) | |__| | |__| | |____   \  /   
 |_____/ \____/|_____/|______|   \/    
        """
        # Print ASCII art in yellow (\033[38;2;255;181;51m is similar to #ffb533)
        print(f"\033[38;2;255;181;51m{ascii_art}\033[0m")
        logger.info(f'Logged in as {self.user} (ID: {self.user.id})')
        logger.info('------')

bot = ServerBuilderBot()

if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN")
    if not token or token == "your_bot_token_here":
        print("Error: DISCORD_TOKEN is not set correctly in your .env file.")
        print("Please check the README.md for instructions.")
        exit(1)
    
    bot.run(token)
