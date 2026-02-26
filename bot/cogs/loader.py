import discord
from discord import app_commands
from discord.ext import commands
from bot.utils.templates import TEMPLATES

class LoaderCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="load", description="Load a server template. Warning: 'destroy' will wipe your server!")
    @app_commands.describe(
        template="Choose a server template to load",
        destroy="Delete ALL existing channels, categories, and roles before loading"
    )
    @app_commands.choices(template=[
        app_commands.Choice(name=t.capitalize(), value=t) for t in TEMPLATES.keys()
    ])
    @app_commands.default_permissions(manage_guild=True)
    async def load(self, interaction: discord.Interaction, template: app_commands.Choice[str], destroy: bool):
        # 1. Permission checks
        if not interaction.user.guild_permissions.manage_guild:
            await interaction.response.send_message("❌ You need the `Manage Server` permission to use this command.", ephemeral=True)
            return
        
        # Check bot permissions
        bot_member = interaction.guild.me
        if not bot_member.guild_permissions.administrator:
            await interaction.response.send_message("❌ I need the `Administrator` permission to build the server properly!", ephemeral=True)
            return

        await interaction.response.send_message(f"⏳ Starting to build `{template.name}`. Destroy mode: `{destroy}`. This might take a minute...", ephemeral=False)

        guild = interaction.guild
        template_data = TEMPLATES[template.value]

        # 2. Destroy logic
        if destroy:
            # Delete Channels and Categories
            for channel in guild.channels:
                try:
                    await channel.delete()
                except Exception as e:
                    print(f"Skipped deleting channel {channel.name}: {e}")

            # Delete Roles (skip bot roles, booster role, and @everyone)
            for role in guild.roles:
                if role.is_default() or role.is_integration() or role.is_bot_managed() or role.is_premium_subscriber():
                    continue
                try:
                    await role.delete()
                except Exception as e:
                    print(f"Skipped deleting role {role.name}: {e}")

        # 3. Rename Server
        try:
            await guild.edit(name=f"AS•{template.value.capitalize()}")
        except Exception as e:
            print(f"Could not change guild name: {e}")

        # 4. Build Roles
        roles_created = {}
        for role_data in template_data.get("roles", []):
            try:
                # Convert dict perms to discord.Permissions
                perms = discord.Permissions()
                for perm_name, perm_val in role_data.get("permissions", {}).items():
                    setattr(perms, perm_name, perm_val)
                
                new_role = await guild.create_role(
                    name=role_data["name"],
                    color=discord.Color(role_data["color"]),
                    permissions=perms,
                    hoist=role_data.get("hoist", False),
                    mentionable=role_data.get("mentionable", False)
                )
                roles_created[role_data["name"]] = new_role
            except Exception as e:
                print(f"Could not create role {role_data['name']}: {e}")

        # 5. Build Categories and Channels
        first_text_channel = None
        for cat_data in template_data.get("categories", []):
            try:
                category = await guild.create_category(cat_data["name"])
                for channel_data in cat_data.get("channels", []):
                    c_type = channel_data["type"]
                    c_name = channel_data["name"]
                    c_topic = channel_data.get("topic", "")

                    new_channel = None
                    if c_type == "text":
                        new_channel = await category.create_text_channel(name=c_name, topic=c_topic)
                        if not first_text_channel:
                            first_text_channel = new_channel
                    elif c_type == "voice":
                        await category.create_voice_channel(name=c_name)
                    elif c_type == "forum":
                        try:
                            # Forums require Community feature enabled, so we fallback to text if it fails
                            await category.create_forum(name=c_name, topic=c_topic)
                        except:
                            await category.create_text_channel(name=c_name, topic=c_topic + " (Forum fallback)")
            except Exception as e:
                print(f"Could not create category {cat_data['name']}: {e}")

        # 6. Setup Community
        try:
            # We can enable community features via edit if it isn't enabled
            if 'COMMUNITY' not in guild.features:
                await guild.edit(
                    community=True,
                    verification_level=discord.VerificationLevel.medium,
                    explicit_content_filter=discord.ContentFilter.all_members
                )
                
                # Setup basic rules and updates channel if community is enabled
                if first_text_channel:
                     await guild.edit(rules_channel=first_text_channel, public_updates_channel=first_text_channel)
        except Exception as e:
            print(f"Could not setup community features (guild might need more requirements met like 2FA): {e}")

        # 7. Final Message
        if first_text_channel:
            try:
                await first_text_channel.send(
                    f"✅ **Server Setup Complete!**\n"
                    f"Template: `{template.value.capitalize()}`\n\n"
                    f"*Credits to something dev (https://something-dev.com)*"
                )
            except:
                pass

async def setup(bot):
    await bot.add_cog(LoaderCog(bot))
