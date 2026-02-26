# Discord Server Creator Bot

This is a powerful Discord bot designed to instantly generate comprehensive server layouts based on pre-defined templates (like Minecraft, Roblox, Memes, Chill Community, and Streamer).

It features a simple slash command to wipe an existing server and rebuild it cleanly, setting up roles, categories, text channels, and voice channels automatically.

## Prerequisites

Before running this bot, you need:

1. **Python 3.9 or higher** installed on your computer.
   - [Download Python here](https://www.python.org/downloads/)
2. **A Discord Bot Token**.
   - Go to the [Discord Developer Portal](https://discord.com/developers/applications).
   - Create a New Application -> Go to "Bot" -> Reset Token and copy your token.
   - **Crucial:** Scroll down on the "Bot" page and enable **all Privileged Gateway Intents** (Presence Intent, Server Members Intent, Message Content Intent).
3. **Invite the bot with Administrator permissions** to the server you want to manage.

## Installation & Setup

### 1. Download the code

Extract this code folder to your computer.

### 2. Set up the Environment Variables

1. Rename the `.env.example` file to `.env`
2. Open the `.env` file in a text editor (like Notepad or VSCode).
3. Replace `your_bot_token_here` with your actual bot token from the Discord Developer Portal.

### 3. Install Dependencies

Open your terminal (Command Prompt or PowerShell on Windows, Terminal on Mac/Linux) and navigate to the folder where you extracted the bot code.

Run this command to create a virtual environment (optional but recommended):

```bash
python -m venv venv
```

Activate the virtual environment:

- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Run the Bot

While still in your terminal (with the virtual environment activated), run:

```bash
python main.py
```

If successful, you should see a message in the console saying the bot is logged in and ready!

## Usage

In your Discord server, type the following command:

`/load <template> <destroy>`

- **template:** Pick the type of server you want to create (e.g., `roblox`, `minecraft`, `memes`, `community`, `creator`).
- **destroy:** Choose `True` if you want the bot to **delete all existing channels, categories, and roles** before building the new template. Choose `False` to just add the new template alongside your existing setup.

### Creating Custom Templates

You can easily create custom templates! Just add a new `.json` file to the `bot/utils/templates/` folder and restart the bot.

Here is a basic example of the required JSON structure (`example.json`):

```json
{
  "roles": [
    {
      "name": "Owner",
      "color": 16711680,
      "permissions": { "administrator": true },
      "hoist": true,
      "mentionable": true
    },
    {
      "name": "Member",
      "color": 8421504,
      "permissions": {},
      "hoist": false,
      "mentionable": false
    }
  ],
  "categories": [
    {
      "name": "INFO",
      "permissions": {
        "@everyone": { "send_messages": false }
      },
      "channels": [
        {
          "type": "text",
          "name": "rules",
          "is_rules": true,
          "sync_permissions": true
        },
        {
          "type": "text",
          "name": "announcements",
          "is_updates": true,
          "sync_permissions": true
        }
      ]
    },
    {
      "name": "CHAT",
      "permissions": {},
      "channels": [
        {
          "type": "text",
          "name": "general",
          "sync_permissions": true
        }
      ]
    }
  ]
}
```

**Important Configuration Key:**

- `@everyone`: Maps to the default `@everyone` role for standard server permissions.
- `sync_permissions`: Set to `true` if you want the channel to inherit the permissions of the category.
- `is_rules` and `is_updates`: If the bot succeeds in setting up a Community Server, it will map these channels internally to the Discord UI's Rules & Updates dropdowns automatically.

### Note on Permissions

You **must** have the `Manage Server` permission in the Discord server to run this command. Ensure all 3 **Privileged Gateway Intents** (Presence Intent, Server Members Intent, Message Content Intent) are activated on the Discord Developer Portal.

---

_Credits to something dev (https://something-dev.com)_
