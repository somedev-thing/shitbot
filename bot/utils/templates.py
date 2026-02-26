"""
Dict structure for templates:
{
    "roles": [
        {"name": "RoleName", "color": 0xHEX, "permissions": {"administrator": True}, "hoist": True, "mentionable": True}
    ],
    "categories": [
        {
            "name": "Category Name",
            "channels": [
                {"type": "text", "name": "channel-name", "topic": "channel topic"},
                {"type": "voice", "name": "Voice Channel Name"},
                {"type": "forum", "name": "forum-name"}
            ]
        }
    ]
}
"""

ROBLOX_TEMPLATE = {
    "roles": [
        {"name": "👑 Owner", "color": 0xff0000, "permissions": {"administrator": True}, "hoist": True, "mentionable": True},
        {"name": "🛡️ Head Admin", "color": 0xff8c00, "permissions": {"manage_guild": True, "manage_roles": True, "manage_channels": True, "kick_members": True, "ban_members": True}, "hoist": True, "mentionable": True},
        {"name": "🔨 Moderator", "color": 0xffd700, "permissions": {"manage_messages": True, "kick_members": True}, "hoist": True, "mentionable": True},
        {"name": "🛠️ Developer", "color": 0x00ff00, "permissions": {}, "hoist": True, "mentionable": True},
        {"name": "🌟 VIP", "color": 0x00ffff, "permissions": {}, "hoist": True, "mentionable": False},
        {"name": "🎮 Player", "color": 0x0000ff, "permissions": {}, "hoist": True, "mentionable": False},
    ],
    "categories": [
        {
            "name": "📌 INFORMATION",
            "channels": [
                {"type": "text", "name": "rules", "topic": "Server rules and guidelines"},
                {"type": "text", "name": "announcements", "topic": "Server announcements"},
                {"type": "text", "name": "game-updates", "topic": "Roblox game updates"},
            ]
        },
        {
            "name": "💬 COMMUNITY",
            "channels": [
                {"type": "text", "name": "general", "topic": "General chat"},
                {"type": "text", "name": "commands", "topic": "Bot commands"},
                {"type": "text", "name": "media", "topic": "Share your screenshots and videos"},
                {"type": "forum", "name": "suggestions", "topic": "Game and server suggestions"},
            ]
        },
        {
            "name": "🎮 GAMING",
            "channels": [
                {"type": "text", "name": "looking-for-group", "topic": "Find people to play with"},
                {"type": "voice", "name": "Gaming VC 1"},
                {"type": "voice", "name": "Gaming VC 2"},
                {"type": "voice", "name": "Gaming VC 3"},
            ]
        },
        {
            "name": "🛠️ DEVELOPMENT",
            "channels": [
                {"type": "text", "name": "dev-announcements", "topic": "Developer news"},
                {"type": "text", "name": "sneak-peeks", "topic": "Upcoming game features"},
                {"type": "text", "name": "bug-reports", "topic": "Report game bugs here"},
            ]
        },
        {
            "name": "🛡️ STAFF AREA",
            "channels": [
                {"type": "text", "name": "staff-chat", "topic": "Private staff discussion"},
                {"type": "text", "name": "bot-logs", "topic": "Moderation logs"},
                {"type": "voice", "name": "Staff Meeting"},
            ]
        }
    ]
}

MINECRAFT_TEMPLATE = {
    "roles": [
        {"name": "👑 Server Owner", "color": 0x8b0000, "permissions": {"administrator": True}, "hoist": True, "mentionable": True},
        {"name": "🛡️ Admin", "color": 0xff4500, "permissions": {"manage_guild": True, "manage_roles": True, "manage_channels": True, "kick_members": True, "ban_members": True}, "hoist": True, "mentionable": True},
        {"name": "🔨 Mod", "color": 0xffa500, "permissions": {"manage_messages": True, "kick_members": True}, "hoist": True, "mentionable": True},
        {"name": "💎 VIP", "color": 0x00ffff, "permissions": {}, "hoist": True, "mentionable": False},
        {"name": "⛏️ Player", "color": 0x8a2be2, "permissions": {}, "hoist": True, "mentionable": False},
    ],
    "categories": [
        {
            "name": "📌 INFO",
            "channels": [
                {"type": "text", "name": "welcome", "topic": "Welcome to the server!"},
                {"type": "text", "name": "rules", "topic": "Server rules"},
                {"type": "text", "name": "announcements", "topic": "Server announcements"},
                {"type": "text", "name": "server-info", "topic": "IP and connection info"},
            ]
        },
        {
            "name": "💬 MAIN CHAT",
            "channels": [
                {"type": "text", "name": "general", "topic": "General chat"},
                {"type": "text", "name": "screenshots", "topic": "Show off your builds"},
                {"type": "text", "name": "memes", "topic": "Minecraft memes"},
                {"type": "text", "name": "bot-commands", "topic": "Bot sandbox"},
            ]
        },
        {
            "name": "🕹️ FACTIONS/SURVIVAL",
            "channels": [
                {"type": "text", "name": "trading", "topic": "In-game trading"},
                {"type": "text", "name": "recruitment", "topic": "Recruit for your faction/town"},
                {"type": "voice", "name": "General VC 1"},
                {"type": "voice", "name": "General VC 2"},
            ]
        },
        {
            "name": "🛡️ STAFF",
            "channels": [
                {"type": "text", "name": "staff-chat", "topic": "Staff only"},
                {"type": "text", "name": "tickets", "topic": "Support tickets"},
                {"type": "voice", "name": "Staff Lounge"},
            ]
        }
    ]
}

MEMES_TEMPLATE = {
    "roles": [
        {"name": "🤡 Meme Lord (Owner)", "color": 0xff69b4, "permissions": {"administrator": True}, "hoist": True, "mentionable": True},
        {"name": "👮 Meme Police (Admin)", "color": 0x1e90ff, "permissions": {"manage_guild": True, "manage_roles": True, "manage_channels": True, "kick_members": True, "ban_members": True}, "hoist": True, "mentionable": True},
        {"name": "🧹 Janitor (Mod)", "color": 0x32cd32, "permissions": {"manage_messages": True}, "hoist": True, "mentionable": True},
        {"name": "🔥 Certified Dank", "color": 0xff4500, "permissions": {}, "hoist": True, "mentionable": False},
        {"name": "🐸 Normie", "color": 0x808080, "permissions": {}, "hoist": True, "mentionable": False},
    ],
    "categories": [
        {
            "name": "📜 THE CONSTITUTION",
            "channels": [
                {"type": "text", "name": "rules", "topic": "Don't break 'em"},
                {"type": "text", "name": "announcements", "topic": "Important stuff"},
            ]
        },
        {
            "name": "🔥 MEME CENTRAL",
            "channels": [
                {"type": "text", "name": "general", "topic": "Talk about stuff"},
                {"type": "text", "name": "dank-memes", "topic": "Post memes here"},
                {"type": "text", "name": "shitposting", "topic": "Absolute garbage only"},
                {"type": "text", "name": "tiktok-reels", "topic": "Short form brain rot"},
            ]
        },
        {
            "name": "🎙️ YELLING",
            "channels": [
                {"type": "voice", "name": "Screaming Room 1"},
                {"type": "voice", "name": "Screaming Room 2"},
                {"type": "voice", "name": "AFK"},
            ]
        }
    ]
}

COMMUNITY_TEMPLATE = {
    "roles": [
        {"name": "👑 Founder", "color": 0x9b59b6, "permissions": {"administrator": True}, "hoist": True, "mentionable": True},
        {"name": "🛡️ Manager", "color": 0xe74c3c, "permissions": {"manage_guild": True, "manage_roles": True, "manage_channels": True, "kick_members": True, "ban_members": True}, "hoist": True, "mentionable": True},
        {"name": "🔨 Moderator", "color": 0x3498db, "permissions": {"manage_messages": True}, "hoist": True, "mentionable": True},
        {"name": "🎉 Server Booster", "color": 0xf1c40f, "permissions": {}, "hoist": True, "mentionable": False},
        {"name": "👋 Member", "color": 0x2ecc71, "permissions": {}, "hoist": True, "mentionable": False},
    ],
    "categories": [
        {
            "name": "👋 WELCOME",
            "channels": [
                {"type": "text", "name": "welcome", "topic": "Welcome new members!"},
                {"type": "text", "name": "rules", "topic": "Server rules"},
                {"type": "text", "name": "announcements", "topic": "Important announcements"},
                {"type": "text", "name": "roles", "topic": "Self-assignable roles"},
            ]
        },
        {
            "name": "💬 CHAT",
            "channels": [
                {"type": "text", "name": "general", "topic": "General discussion"},
                {"type": "text", "name": "media", "topic": "Pictures and videos"},
                {"type": "text", "name": "bot-commands", "topic": "Use bot commands here"},
                {"type": "text", "name": "memes", "topic": "Funny pictures"},
            ]
        },
        {
            "name": "🎨 HOBBIES",
            "channels": [
                {"type": "text", "name": "gaming", "topic": "Gaming talk"},
                {"type": "text", "name": "music", "topic": "Share your favorite tunes"},
                {"type": "text", "name": "art", "topic": "Share your art"},
            ]
        },
        {
            "name": "🔊 VOICE",
            "channels": [
                {"type": "voice", "name": "Lounge"},
                {"type": "voice", "name": "Gaming"},
                {"type": "voice", "name": "Music"},
                {"type": "voice", "name": "AFK"},
            ]
        }
    ]
}

CREATOR_TEMPLATE = {
    "roles": [
        {"name": "🎥 Creator", "color": 0xe74c3c, "permissions": {"administrator": True}, "hoist": True, "mentionable": True},
        {"name": "🛡️ Head Mod", "color": 0x9b59b6, "permissions": {"manage_guild": True, "manage_roles": True, "manage_channels": True, "kick_members": True, "ban_members": True}, "hoist": True, "mentionable": True},
        {"name": "🔨 Mod", "color": 0x3498db, "permissions": {"manage_messages": True}, "hoist": True, "mentionable": True},
        {"name": "💎 Twitch Sub / YouTube Member", "color": 0xf1c40f, "permissions": {}, "hoist": True, "mentionable": True},
        {"name": "👋 Follower / Subscriber", "color": 0x2ecc71, "permissions": {}, "hoist": True, "mentionable": False},
    ],
    "categories": [
        {
            "name": "📌 INFO",
            "channels": [
                {"type": "text", "name": "rules", "topic": "Server rules"},
                {"type": "text", "name": "announcements", "topic": "Stream/Video announcements"},
                {"type": "text", "name": "socials", "topic": "Links to my socials"},
            ]
        },
        {
            "name": "💬 COMMUNITY",
            "channels": [
                {"type": "text", "name": "general", "topic": "General chat"},
                {"type": "text", "name": "stream-chat", "topic": "Chat during live streams!"},
                {"type": "text", "name": "content-ideas", "topic": "Suggest ideas for videos/streams"},
                {"type": "text", "name": "memes", "topic": "Memes"},
            ]
        },
        {
            "name": "💎 VIP SUBSCRIBERS",
            "channels": [
                {"type": "text", "name": "sub-chat", "topic": "Exclusive chat for subs!"},
                {"type": "voice", "name": "Sub Voice"},
            ]
        },
        {
            "name": "🎙️ VOICE",
            "channels": [
                {"type": "voice", "name": "Lounge"},
                {"type": "voice", "name": "Gaming 1"},
                {"type": "voice", "name": "Gaming 2"},
            ]
        }
    ]
}

TEMPLATES = {
    "roblox": ROBLOX_TEMPLATE,
    "minecraft": MINECRAFT_TEMPLATE,
    "memes": MEMES_TEMPLATE,
    "community": COMMUNITY_TEMPLATE,
    "creator": CREATOR_TEMPLATE
}
