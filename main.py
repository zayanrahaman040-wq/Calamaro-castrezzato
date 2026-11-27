import discord
from discord.ext import commands
from discord import app_commands
import os, datetime

# ===== I TUOI ID - GIA' MESSI =====
GUILD_ID = 1561473688476327956
LOG_CHANNEL_ID = 1570870426169647237
TICKET_CHANNEL_ID = 1570938800052379658
CHECK_CHANNEL_ID = 1572726693100134410
SYNC_PASSWORD = "67"

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

# ===== LOG =====
async def send_log(testo):
    try:
        canale = bot.get_channel(LOG_CHANNEL_ID)
        if canale:
            embed = discord.Embed(title="📋 REGISTRO LOG", description=testo, color=0x2b2d31)
            await canale.send(embed=embed)
    except Exception as e:
        print(f"Errore log: {e}")

# ===== BOTTONI CHECK =====
class CheckView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="✅ INIZIA CHECK", style=discord.ButtonStyle.green)
    async def c1(self, interaction, button):
        await interaction.response.send_message("✅ Check iniziato!", ephemeral=True)
        await send_log(f"✅ CHECK INIZIATO da {interaction.user.mention}")
    @discord.ui.button(label="🛑 FERMA CHECK", style=discord.ButtonStyle.red)
    async def c2(self, interaction, button):
        await interaction.response.send_message("🛑 Check fermato!", ephemeral=True)
        await send_log(f"🛑 CHECK FERMATO da {interaction.user.mention}")
    @discord.ui.button(label="📋 VEDI LOG", style=discord.ButtonStyle.blurple)
    async def c3(self, interaction, button):
        await interaction.response.send_message("📋 Controlla #log", ephemeral=True)
    @discord.ui.button(label="🔄 SYNC", style=discord.ButtonStyle.gray)
    async def c4(self, interaction, button):
        await interaction.response.send_message("🔄 Usa /sync password: 67", ephemeral=True)

# ===== BOTTONI TICKET =====
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="🎫 APRI TICKET", style=discord.ButtonStyle.green)
    async def t1(self, interaction, button):
        await interaction.response.send_message("🎫 Ticket aperto! Uno staff ti aiuterà.", ephemeral=True)
        await send_log(f"🎫 TICKET APERTO da {interaction.user.mention}")
    @discord.ui.button(label="🚨 SEGNALA PLAYER", style=discord.ButtonStyle.red)
    async def t2(self, interaction, button):
        await interaction.response.send_message("🚨 Scrivi nome player + cosa ha fatto", ephemeral=True)
        await send_log(f"🚨 SEGNALA PLAYER da {interaction.user.mention}")
    @discord.ui.button(label="✅ WHITELIST", style=discord.ButtonStyle.blurple)
    async def t3(self, interaction, button):
        await interaction.response.send_message("✅ Whitelist aperta! Rispondi alle domande.", ephemeral=True)
    @discord.ui.button(label="🛡️ SEGNALA STAFF", style=discord.ButtonStyle.gray)
    async def t4(self, interaction, button):
        await interaction.response.send_message("🛡️ Segnalazione staff inviata in privato.", ephemeral=True)
    @discord.ui.button(label="🐛 SEGNALA BUG", style=discord.ButtonStyle.gray)
    async def t5(self, interaction, button):
        await interaction.response.send_message("🐛 Descrivi il bug!", ephemeral=True)
    @discord.ui.button(label="❌ CHIUDI TICKET", style=discord.ButtonStyle.red)
    async def t6(self, interaction, button):
        await interaction.response.send_message("❌ Ticket chiuso!", ephemeral=True)
        await send_log(f"❌ TICKET CHIUSO da {interaction.user.mention}")

# ===== BOTTONI SERVER =====
class ServerView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="🟢 APRI SERVER", style=discord.ButtonStyle.green)
    async def s1(self, interaction, button):
        await interaction.response.send_message("🟢 **SERVER APERTO!** @everyone Entrate in gioco!")
        await send_log(f"🟢 SERVER APERTO da {interaction.user.mention}")
    @discord.ui.button(label="🔴 CHIUDI SERVER", style=discord.ButtonStyle.red)
    async def s2(self, interaction, button):
        await interaction.response.send_message("🔴 **SERVER CHIUSO!** Grazie a tutti!")
        await send_log(f"🔴 SERVER CHIUSO da {interaction.user.mention}")
    @discord.ui.button(label="🔄 RESTART", style=discord.ButtonStyle.gray)
    async def s3(self, interaction, button):
        await interaction.response.send_message("🔄 Restart in corso... aspettate 2 minuti", ephemeral=True)
        await send_log(f"🔄 RESTART da {interaction.user.mention}")
    @discord.ui.button(label="🛠️ MANUTENZIONE", style=discord.ButtonStyle.gray)
    async def s4(self, interaction, button):
        await interaction.response.send_message("🛠️ Server in manutenzione!", ephemeral=True)
        await send_log(f"🛠️ MANUTENZIONE da {interaction.user.mention}")
    @discord.ui.button(label="📢 ANNUNCIO", style=discord.ButtonStyle.blurple)
    async def s5(self, interaction, button):
        await interaction.response.send_message("📢 Usa /annuncio per mandare un annuncio", ephemeral=True)
    @discord.ui.button(label="📊 STATO SERVER", style=discord.ButtonStyle.blurple)
    async def s6(self, interaction, button):
        await interaction.response.send_message("📊 Server ONLINE - Usa /stato-server per dettagli", ephemeral=True)

# ===== BOTTONI STAFF =====
class StaffView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="⚠️ WARN", style=discord.ButtonStyle.gray)
    async def st1(self, interaction, button): await interaction.response.send_message("Usa /warn @utente motivo", ephemeral=True)
    @discord.ui.button(label="🔨 BAN", style=discord.ButtonStyle.red)
    async def st2(self, interaction, button): await interaction.response.send_message("Usa /ban @utente motivo", ephemeral=True)
    @discord.ui.button(label="👢 KICK", style=discord.ButtonStyle.gray)
    async def st3(self, interaction, button): await interaction.response.send_message("Usa /kick @utente motivo", ephemeral=True)
    @discord.ui.button(label="🔇 MUTE", style=discord.ButtonStyle.gray)
    async def st4(self, interaction, button): await interaction.response.send_message("Usa /mute @utente", ephemeral=True)
    @discord.ui.button(label="🔓 UNBAN", style=discord.ButtonStyle.green)
    async def st5(self, interaction, button): await interaction.response.send_message("Usa /unban ID", ephemeral=True)
    @discord.ui.button(label="🧹 CLEAR", style=discord.ButtonStyle.gray)
    async def st6(self, interaction, button): await interaction.response.send_message("Usa /clear 10", ephemeral=True)
    @discord.ui.button(label="🔒 LOCK", style=discord.ButtonStyle.gray)
    async def st7(self, interaction, button): await interaction.response.send_message("🔒 Canale bloccato! Usa /lock", ephemeral=True)
    @discord.ui.button(label="🔓 UNLOCK", style=discord.ButtonStyle.green)
    async def st8(self, interaction, button): await interaction.response.send_message("🔓 Canale sbloccato! Usa /unlock", ephemeral=True)

# ===== BOTTONI WHITELIST =====
class WhitelistView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="✅ ACCETTA", style=discord.ButtonStyle.green)
    async def w1(self, interaction, button):
        await interaction.response.send_message("✅ Whitelist accettata!", ephemeral=True)
        await send_log(f"✅ WHITELIST ACCETTATA da {interaction.user.mention}")
    @discord.ui.button(label="❌ RIFIUTA", style=discord.ButtonStyle.red)
    async def w2(self, interaction, button):
        await interaction.response.send_message("❌ Whitelist rifiutata!", ephemeral=True)
        await send_log(f"❌ WHITELIST RIFIUTATA da {interaction.user.mention}")
    @discord.ui.button(label="❓ DOMANDE RP", style=discord.ButtonStyle.blurple)
    async def w3(self, interaction, button): await interaction.response.send_message("Domande RP: Cos'è RDM? Cos'è VDM? Cos'è FailRP?", ephemeral=True)
    @discord.ui.button(label="📋 VEDI RISPOSTE", style=discord.ButtonStyle.gray)
    async def w4(self, interaction, button): await interaction.response.send_message("Controlla #log per le risposte", ephemeral=True)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")
    try:
        synced = await tree.sync(guild=discord.Object(id=GUILD_ID))
        print(f"Syncati {len(synced)} comandi")
    except Exception as e: print(e)
        
    try:
        synced = await tree.sync(guild=discord.Object(id=GUILD_ID))
        print(f"Syncati {len(synced)} comandi")
    except Exception as e: print(e)

# ===== PANNELLI =====
@tree.command(name="pannello-check", description="Pannello check con bottoni", guild=discord.Object(id=GUILD_ID))
async def pannello_check(interaction: discord.Interaction):
    e = discord.Embed(title="✅ CHECK", description="Usa i bottoni qui sotto", color=0x00ff00)
    await interaction.response.send_message(embed=e, view=CheckView())

@tree.command(name="pannello-ticket", description="Pannello ticket", guild=discord.Object(id=GUILD_ID))
async def pannello_ticket(interaction: discord.Interaction):
    e = discord.Embed(title="🎫 TICKET", description="Scegli un bottone", color=0x5865F2)
    await interaction.response.send_message(embed=e, view=TicketView())

@tree.command(name="pannello-server", description="Pannello server", guild=discord.Object(id=GUILD_ID))
async def pannello_server(interaction: discord.Interaction):
    e = discord.Embed(title="🟢 SERVER", description="Gestione server", color=0x00ff00)
    await interaction.response.send_message(embed=e, view=ServerView())

@tree.command(name="pannello-staff", description="Pannello staff", guild=discord.Object(id=GUILD_ID))
async def pannello_staff(interaction: discord.Interaction):
    e = discord.Embed(title="👑 STAFF", description="Comandi rapidi staff", color=0xff0000)
    await interaction.response.send_message(embed=e, view=StaffView())

@tree.command(name="pannello-whitelist", description="Pannello whitelist", guild=discord.Object(id=GUILD_ID))
async def pannello_whitelist(interaction: discord.Interaction):
    e = discord.Embed(title="✅ WHITELIST", description="Gestione whitelist", color=0x5865F2)
    await interaction.response.send_message(embed=e, view=WhitelistView())

# ===== STAFF =====
@tree.command(name="sync", description="Sincronizza comandi - password: 67", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(password="Password staff")
async def sync_cmd(interaction: discord.Interaction, password: str):
    if password != SYNC_PASSWORD:
        await interaction.response.send_message("❌ Password sbagliata!", ephemeral=True)
        await send_log(f"❌ SYNC FALLITO da {interaction.user.mention}")
        return
    await tree.sync(guild=discord.Object(id=GUILD_ID))
    await interaction.response.send_message("✅ Sync fatto!", ephemeral=True)
    await send_log(f"🔄 SYNC da {interaction.user.mention}")

@tree.command(name="check", description="Inizia check", guild=discord.Object(id=GUILD_ID))
async def check_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("✅ Check iniziato! Tutti in #check")
    await send_log(f"✅ CHECK da {interaction.user.mention}")

@tree.command(name="stopcheck", description="Ferma check", guild=discord.Object(id=GUILD_ID))
async def stopcheck_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("🛑 Check fermato!")
    await send_log(f"🛑 STOPCHECK da {interaction.user.mention}")

@tree.command(name="warn", description="Warna utente", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(utente="Utente", motivo="Motivo")
async def warn_cmd(interaction: discord.Interaction, utente: discord.Member, motivo: str):
    await interaction.response.send_message(f"⚠️ {utente.mention} warnato per: {motivo}")
    await send_log(f"⚠️ WARN - {utente.mention} da {interaction.user.mention} - {motivo}")

@tree.command(name="ban", description="Banna utente", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(utente="Utente", motivo="Motivo")
async def ban_cmd(interaction: discord.Interaction, utente: discord.Member, motivo: str):
    await utente.ban(reason=motivo)
    await interaction.response.send_message(f"🔨 {utente.mention} bannato per: {motivo}")
    await send_log(f"🔨 BAN - {utente.mention} da {interaction.user.mention} - {motivo}")

@tree.command(name="unban", description="Sbanna utente", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(id_utente="ID utente")
async def unban_cmd(interaction: discord.Interaction, id_utente: str):
    await interaction.response.send_message(f"🔓 Unban {id_utente}")
    await send_log(f"🔓 UNBAN {id_utente} da {interaction.user.mention}")

@tree.command(name="kick", description="Kick utente", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(utente="Utente", motivo="Motivo")
async def kick_cmd(interaction: discord.Interaction, utente: discord.Member, motivo: str):
    await utente.kick(reason=motivo)
    await interaction.response.send_message(f"👢 {utente.mention} kickato")
    await send_log(f"👢 KICK - {utente.mention} da {interaction.user.mention} - {motivo}")

@tree.command(name="mute", description="Muta utente 10 min", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(utente="Utente")
async def mute_cmd(interaction: discord.Interaction, utente: discord.Member):
    await utente.timeout(discord.utils.utcnow() + datetime.timedelta(minutes=10))
    await interaction.response.send_message(f"🔇 {utente.mention} mutato 10 min")
    await send_log(f"🔇 MUTE - {utente.mention} da {interaction.user.mention}")

@tree.command(name="clear", description="Cancella messaggi", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(quantita="Quanti messaggi")
async def clear_cmd(interaction: discord.Interaction, quantita: int):
    await interaction.response.defer(ephemeral=True)
    await interaction.channel.purge(limit=quantita)
    await interaction.followup.send(f"🧹 Cancellati {quantita} messaggi", ephemeral=True)
    await send_log(f"🧹 CLEAR {quantita} da {interaction.user.mention}")

@tree.command(name="apertura-server", description="Apri server", guild=discord.Object(id=GUILD_ID))
async def apertura(interaction: discord.Interaction):
    await interaction.response.send_message("🟢 **SERVER APERTO!** @everyone Entrate!")
    await send_log(f"🟢 SERVER APERTO da {interaction.user.mention}")

@tree.command(name="chiusura-server", description="Chiudi server", guild=discord.Object(id=GUILD_ID))
async def chiusura(interaction: discord.Interaction):
    await interaction.response.send_message("🔴 **SERVER CHIUSO!** Grazie a tutti!")
    await send_log(f"🔴 SERVER CHIUSO da {interaction.user.mention}")

@tree.command(name="annuncio", description="Manda annuncio", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(testo="Testo annuncio")
async def annuncio_cmd(interaction: discord.Interaction, testo: str):
    await interaction.response.send_message(f"📢 **ANNUNCIO**\n{testo}\n\nDa: {interaction.user.mention}")
    await send_log(f"📢 ANNUNCIO da {interaction.user.mention} - {testo}")

@tree.command(name="stato-server", description="Stato server", guild=discord.Object(id=GUILD_ID))
async def stato(interaction: discord.Interaction):
    await interaction.response.send_message("📊 Server ONLINE - 0/100 giocatori - Check in #check")
    await send_log(f"📊 STATO SERVER richiesto da {interaction.user.mention}")

@tree.command(name="help", description="Lista comandi", guild=discord.Object(id=GUILD_ID))
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("**COMANDI:** /check /stopcheck /warn /ban /kick /mute /clear /apertura-server /chiusura-server /annuncio /stato-server /pannello-check /pannello-ticket /pannello-server /pannello-staff /pannello-whitelist /sync /ping /help", ephemeral=True)

@tree.command(name="ping", description="Ping bot", guild=discord.Object(id=GUILD_ID))
async def ping_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(f"🏓 Pong! {round(bot.latency*1000)}ms", ephemeral=True)

bot.run(os.getenv("DISCORD_TOKEN"))
