"""Configuration + tiny in-memory state for Avengers Mate."""

import os

from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "1557035700287836170"))
# Main admin role. If Render sets ADMIN_ROLE_ID, that value wins —
# set it to 1003156847475314750 there too (or leave it unset).
ADMIN_ROLE_ID = int(os.getenv("ADMIN_ROLE_ID", "1003156847475314750"))
PARTICIPANT_ROLE_ID = int(os.getenv("PARTICIPANT_ROLE_ID", "1573531215129219182"))
PORT = int(os.getenv("PORT", "10000"))

# Invite DM settings (edit these values for your server).
INVITE_MESSAGE = os.getenv(
    "INVITE_MESSAGE",
    "__**Cricket Avengers**__\n\n"
    "Play Ultimate matches with Cricket Avengers !!\n\n"
    ">  based on true cricket knowledge\n\n"
    "__Facilities :__\n"
    "1. Multiplayer / 1v1 / solo matches \n"
    "2. Tournaments \n"
    "3. Auctions + events \n"
    "4. Live match support with AI \n\n"
    "Made by : <@1003156847475314750> \n"
    "bot link : https://discord.com/oauth2/authorize?client_id=1558053518739505172&permissions=0&integration_type=0&scope=bot\n\n"
    "https://discord.gg/WDN9EqNpef",
)
SERVER_INVITE_LINK = os.getenv("SERVER_INVITE_LINK", "https://discord.gg/WDN9EqNpef")
CRICKET_AVENGERS_BOT_LINK = os.getenv(
    "CRICKET_AVENGERS_BOT_LINK",
    "https://discord.com/oauth2/authorize?client_id=1558053518739505172&permissions=0&integration_type=0&scope=bot",
)

if not DISCORD_TOKEN:
    token_like = sorted(
        key for key in os.environ if "TOKEN" in key.upper() or "DISCORD" in key.upper()
    )
    print(f"Token-related env vars seen by the bot: {token_like or '(none)'}")
    raise RuntimeError(
        "DISCORD_TOKEN is missing. Add an environment variable named DISCORD_TOKEN "
        "with your bot token in your host panel, then restart the service."
    )


# Everything here resets when the bot restarts. That is intentional: no database, no setup.
state = {
    "tourney_role_id": PARTICIPANT_ROLE_ID,
    "announcement_channel_id": None,  # set automatically by /tourney rules
    "timers": [],                     # running asyncio tasks
    "participants": set(),            # member IDs added through /tmembers
}
