import discord
from discord import app_commands
from discord.ext import commands
import logging
from bot.utils.templates import TEMPLATES

logger = logging.getLogger('discord')

class LoaderCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # We dynamically populate choices but cap it at 25 due to Discord's limit
    template_choices = [app_commands.Choice(name=t.capitalize(), value=t) for t in list(TEMPLATES.keys())[:25]]
    
    # If no templates are found (e.g. initial setup without JSONs), provide a dummy fallback to prevent errors
    if not template_choices:
        template_choices = [app_commands.Choice(name="None (Add JSONs to templates/)", value="none")]

    @app_commands.command(name="load", description="Load a server template. Warning: 'destroy' will wipe your server!")
    @app_commands.describe(
        template="Choose a server template to load",
        destroy="Delete ALL existing channels, categories, and roles before loading"
    )
    @app_commands.choices(template=template_choices)
    @app_commands.default_permissions(manage_guild=True)
    async def load(self, interaction: discord.Interaction, template: app_commands.Choice[str], destroy: bool):
        if template.value == "none":
            await interaction.response.send_message("❌ No templates found. Please add JSON files to `bot/utils/templates/` and restart the bot.", ephemeral=True)
            return

        # 1. Permission checks
        if not interaction.user.guild_permissions.manage_guild:
            await interaction.response.send_message("❌ You need the `Manage Server` permission to use this command.", ephemeral=True)
            return
        
        # Check bot permissions
        bot_member = interaction.guild.me
        if not bot_member.guild_permissions.administrator:
            await interaction.response.send_message("❌ I need the `Administrator` permission to build the server properly!", ephemeral=True)
            return

        logger.info(f"User {interaction.user} (ID: {interaction.user.id}) initiated load for template '{template.value}' in guild '{interaction.guild.name}' ({interaction.guild.id}). Destroy mode: {destroy}")
        await interaction.response.send_message(f"⏳ Starting to build `{template.value.capitalize()}`. Destroy mode: `{destroy}`. This might take a minute...", ephemeral=False)

        guild = interaction.guild
        template_data = TEMPLATES.get(template.value)

        if not template_data:
            await interaction.followup.send("❌ Error: Template data could not be loaded. Please check the JSON file.", ephemeral=True)
            return

        # 2. Destroy logic
        if destroy:
            logger.info(f"Destroying existing channels and roles in {guild.name}...")
            # Delete Channels and Categories
            for channel in guild.channels:
                try:
                    await channel.delete()
                except Exception as e:
                    logger.warning(f"Skipped deleting channel {channel.name}: {e}")

            # Delete Roles (skip bot roles, booster role, and @everyone)
            for role in guild.roles:
                if role.is_default() or role.is_integration() or role.is_bot_managed() or role.is_premium_subscriber():
                    continue
                try:
                    await role.delete()
                except Exception as e:
                    logger.warning(f"Skipped deleting role {role.name}: {e}")

        # 3. Rename Server
        try:
            await guild.edit(name=f"AS•{template.value.capitalize()}")
        except Exception as e:
            logger.error(f"Could not change guild name: {e}")

        # 4. Build Roles
        roles_created = {}
        for role_data in template_data.get("roles", []):
            try:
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
                logger.info(f"Created role: {new_role.name}")
            except Exception as e:
                logger.error(f"Could not create role {role_data.get('name')}: {e}")

        # Helper method for parsing permissions
        def parse_perms(perm_dict):
            overwrites = {}
            for target_name, perms_data in perm_dict.items():
                if target_name == "@everyone":
                    target = guild.default_role
                else:
                    target = roles_created.get(target_name)
                    
                if target:
                    allow = discord.Permissions()
                    deny = discord.Permissions()
                    for p_name, p_val in perms_data.items():
                        if p_val:
                            setattr(allow, p_name, True)
                        else:
                            setattr(deny, p_name, True)
                    overwrites[target] = discord.PermissionOverwrite.from_pair(allow, deny)
            return overwrites

        # 5. Build Categories and Channels
        first_text_channel = None
        rules_channel = None
        updates_channel = None

        for cat_data in template_data.get("categories", []):
            try:
                cat_perms = parse_perms(cat_data.get("permissions", {}))
                category = await guild.create_category(cat_data["name"], overwrites=cat_perms)
                logger.info(f"Created category: {category.name}")
                
                for channel_data in cat_data.get("channels", []):
                    c_type = channel_data.get("type", "text")
                    c_name = channel_data.get("name", "channel")
                    c_topic = channel_data.get("topic", "")
                    c_sync = channel_data.get("sync_permissions", True)
                    
                    c_overwrites = cat_perms if c_sync else parse_perms(channel_data.get("permissions", {}))

                    new_channel = None
                    if c_type == "text":
                        new_channel = await category.create_text_channel(name=c_name, topic=c_topic, overwrites=c_overwrites)
                        if not first_text_channel:
                            first_text_channel = new_channel
                    elif c_type == "voice":
                        await category.create_voice_channel(name=c_name, overwrites=c_overwrites)
                    elif c_type == "forum":
                        try:
                            # Forums require Community feature enabled, so we fallback to text if it fails
                            await category.create_forum(name=c_name, topic=c_topic, overwrites=c_overwrites)
                        except:
                            await category.create_text_channel(name=c_name, topic=c_topic + " (Forum fallback)", overwrites=c_overwrites)
                    
                    if new_channel:
                        if channel_data.get("is_rules"):
                            rules_channel = new_channel
                        if channel_data.get("is_updates"):
                            updates_channel = new_channel

            except Exception as e:
                logger.error(f"Could not create category {cat_data.get('name')}: {e}")

        # 6. Setup Community
        try:
            if 'COMMUNITY' not in guild.features:
                logger.info("Attempting to enable Community features...")
                await guild.edit(
                    community=True,
                    verification_level=discord.VerificationLevel.medium,
                    explicit_content_filter=discord.ContentFilter.all_members
                )
                
                logger.info(f"Setting rules channel to {rules_channel} and updates channel to {updates_channel}")
                # Setting rules and updates channel requires the channel references
                if rules_channel or updates_channel:
                    kwargs = {}
                    if rules_channel:
                        kwargs['rules_channel'] = rules_channel
                    if updates_channel:
                        kwargs['public_updates_channel'] = updates_channel
                    
                    await guild.edit(**kwargs)
        except Exception as e:
            logger.error(f"Could not setup community features (guild might need more requirements met like 2FA): {e}")

        # 7. Final Message & Ad Embed
        send_channel = first_text_channel or rules_channel or updates_channel
        if send_channel:
            try:
                embed = discord.Embed(
                    title="🚀 Server Setup Complete!",
                    description=f"Your server has been successfully built using the `{template.value.capitalize()}` template.",
                    color=0xffb533  # Amber Yellow
                )
                embed.add_field(name="Looking for the ultimate multipurpose bot?", value="[Invite Nyra](https://nyra.lol) - The only bot you'll ever need for your server.", inline=False)
                embed.set_footer(text="Credits to something dev (https://something-dev.com)")

                await send_channel.send(content=interaction.user.mention, embed=embed)
                logger.info("Sent completion embed successfully.")
            except Exception as e:
                logger.error(f"Failed to send completion embed: {e}")

async def setup(bot):
    await bot.add_cog(LoaderCog(bot))
