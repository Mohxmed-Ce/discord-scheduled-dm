
import os
import asyncio
import discord

from datetime import datetime
from zoneinfo import ZoneInfo


# =====================================
# CONFIGURATION
# =====================================

TOKEN = os.environ["DISCORD_TOKEN"]

GUILD_ID = 1583195980805701705
USER_ID = 808788848250716200

LINK = "https://mohxmed-ce.github.io/discord-scheduled-dm/"

TARGET = datetime(
    2026, 12, 18, 0, 0, 0,
    tzinfo=ZoneInfo("Europe/Paris")
)


# =====================================
# CONFIGURATION DU BOT
# =====================================

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)


# =====================================
# LANCEMENT DU BOT
# =====================================

@client.event
async def on_ready():

    print(f"Bot connecté : {client.user}")

    now = datetime.now(ZoneInfo("Europe/Paris"))

    if now >= TARGET:
        print("La date prévue est dépassée. Aucun message envoyé.")
        await client.close()
        return

    delay = (TARGET - now).total_seconds()

    print(f"Envoi programmé dans {delay} secondes.")

    await asyncio.sleep(delay)

    try:
        guild = client.get_guild(GUILD_ID)

        if guild is None:
            guild = await client.fetch_guild(GUILD_ID)

        member = await guild.fetch_member(USER_ID)

        await member.send(LINK)

        print("Message privé envoyé avec succès !")

    except discord.Forbidden:
        print("Impossible d'envoyer le DM : accès refusé.")

    except discord.NotFound:
        print("Utilisateur ou serveur introuvable.")

    except discord.HTTPException as error:
        print(f"Erreur Discord : {error}")

    except Exception as error:
        print(f"Erreur inattendue : {error}")

    finally:
        await client.close()


# =====================================
# CONNEXION
# =====================================

client.run(TOKEN)
