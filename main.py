import discord
from discord.ext import commands
from discord import app_commands
import asyncio
import json
import os
import traceback
from datetime import datetime

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== SETTING MIPI STORE =====
ADMIN_IDS = [123456789012345678]
LOG_CHANNEL_ID = 1577221997166067754
VOUCH_CHANNEL_ID = 1561769924085686384
REPUTATION_CHANNEL_ID = 1577220129840955422

# ===== BANNER MIPI STORE =====
BANNER_MIPI = "https://raw.githubusercontent.com/mipistore/mipi-music-bot/main/IMG_7920.jpeg"
PRICELIST_BANNER_URL = BANNER_MIPI
VOUCH_BANNER_URL = BANNER_MIPI
TOPSULTAN_BANNER_URL = BANNER_MIPI
TICKET_BANNER_URL = ""
REPUTATION_BANNER_URL = ""

def is_admin_slash(i: discord.Interaction):
    return i.user.id in ADMIN_IDS or i.user.guild_permissions.administrator
def is_admin_ctx(ctx):
    return ctx.author.id in ADMIN_IDS or ctx.author.guild_permissions.administrator

PINK = 0xFF70A6
BLUE_BAR = 0x5865F2
DARK = 0x2B2D31

PL_FILE = "pricelist.json"
TICKET_FILE = "ticket_counter.json"
VOUCH_FILE = "vouch_counter.json"
REPUTATION_FILE = "reputation_counter.json"
EMOJI_FILE = "emoji_config.json"

# ===== 🛡️ SISTEM ANTI ERROR - MIPI STORE =====
def log_error(tag, e):
    print(f"❌ [{tag}] ERROR: {e}")
    traceback.print_exc()

async def safe_send_interaction(i: discord.Interaction, **kwargs):
    """Kirim balasan slash, anti did not respond!"""
    try:
        if not i.response.is_done():
            await i.response.send_message(**kwargs)
            return True
        else:
            await i.followup.send(**kwargs)
            return True
    except Exception as e:
        log_error("SAFE_SEND_INTERACTION", e)
        try:
            await i.followup.send("❌ Bot error, coba lagi ya! Kalo masih error, tag admin!", ephemeral=True)
        except:
            pass
        return False

async def safe_send_channel(channel, **kwargs):
    """Kirim ke channel, anti crash!"""
    try:
        await channel.send(**kwargs)
        return True
    except Exception as e:
        log_error("SAFE_SEND_CHANNEL", e)
        return False

async def safe_delete_message(msg):
    try:
        await msg.delete()
    except:
        pass

@bot.event
async def on_command_error(ctx, error):
    # Biar prefix command gak crash kalo error!
    if isinstance(error, commands.CommandNotFound):
        return
    if isinstance(error, commands.MissingPermissions):
        try: await ctx.send("❌ Lu gak ada izin!", delete_after=5)
        except: pass
        return
    log_error(f"PREFIX {ctx.command}", error)
    try:
        await ctx.send("❌ Ada error, coba lagi ya! Udah gue catet errornya!", delete_after=10)
    except:
        pass

@bot.event
async def on_app_command_error(i: discord.Interaction, error):
    log_error(f"SLASH {i.command.name if i.command else 'unknown'}", error)
    try:
        if not i.response.is_done():
            await i.response.send_message("❌ Ada error, coba lagi ya! Udah gue catet errornya!", ephemeral=True)
        else:
            await i.followup.send("❌ Ada error, coba lagi ya!", ephemeral=True)
    except:
        pass

# ===== EMOJI SYSTEM =====
EMOJI_DEFAULT = {
    "ticket": "🎫", "ticket_open": "🎫", "close": "🔒", "claim": "🛡️", "done": "✅",
    "pricelist": "🏷️", "vouch": "📌", "vouch_star": "⭐", "reputation": "⭐",
    "buyer": "👤", "produk": "➕", "nominal": "🪙", "tanggal": "📅",
    "status": "✅", "testi": "🎫", "thanks": "🌟"
}
def load_emoji():
    try:
        d = json.load(open(EMOJI_FILE))
        for k, v in EMOJI_DEFAULT.items():
            if k not in d: d[k] = v
        return d
    except Exception as e:
        log_error("LOAD_EMOJI", e)
        try: json.dump(EMOJI_DEFAULT, open(EMOJI_FILE,"w"), indent=2)
        except: pass
        return EMOJI_DEFAULT
def save_emoji(d):
    try: json.dump(d, open(EMOJI_FILE,"w"), indent=2)
    except Exception as e: log_error("SAVE_EMOJI", e)
def E(key):
    try: return load_emoji().get(key, EMOJI_DEFAULT.get(key, "✨"))
    except: return "✨"

# ===== PRICELIST MIPI STORE - 11 KATEGORI =====
PRICELIST_DEFAULT = {
    "vilog": {"title": "Robux Vilog", "emoji": "🎫", "items": "• 100 Robux - Rp 18.500\n• 200 Robux - Rp 35.000\n• 300 Robux - Rp 51.000\n• 400 Robux - Rp 68.000\n• 500 Robux - Rp 80.000\n• 600 Robux - Rp 97.000\n• 700 Robux - Rp 114.000\n• 800 Robux - Rp 132.000\n• 900 Robux - Rp 151.000\n• 1000 Robux - Rp 160.000\n• 1500 Robux - Rp 245.000\n• 2000 Robux - Rp 310.000\n• 5000 Robux - Rp 775.000\n• 10000 Robux - Rp 1.500.000"},
    "send": {"title": "Robux Send", "emoji": "🎫", "items": "• 100 Robux - Rp 15.500\n• 200 Robux - Rp 31.000\n• 300 Robux - Rp 46.500\n• 400 Robux - Rp 62.000\n• 500 Robux - Rp 73.000\n• 600 Robux - Rp 88.000\n• 700 Robux - Rp 108.000\n• 800 Robux - Rp 118.000\n• 900 Robux - Rp 133.000\n• 1000 Robux - Rp 145.000\n• 1500 Robux - Rp 218.000\n• 2000 Robux - Rp 290.000\n• 5000 Robux - Rp 725.000\n• 10000 Robux - Rp 1.450.000"},
    "payout": {"title": "Robux Payout", "emoji": "🎫", "items": "• 500 Robux - Rp 67.500\n• 1000 Robux - Rp 135.000\n• 1500 Robux - Rp 202.500\n• 2000 Robux - Rp 270.000\n• 5000 Robux - Rp 675.000\n• 10000 Robux - Rp 1.350.000\n• Min Order 500 | Rate 135"},
    "serverboost": {"title": "Server Boost", "emoji": "🚀", "items": "• [1 BULAN]\n• 2x Boost - Rp 25.000\n• 4x Boost - Rp 40.000\n• 6x Boost - Rp 55.000\n• 14x Boost - Rp 120.000\n• [3 BULAN]\n• 2x Boost - Rp 35.000\n• 4x Boost - Rp 60.000\n• 6x Boost - Rp 85.000\n• 14x Boost - Rp 165.000\n• 20x Boost - Rp 200.000"},
    "nitro": {"title": "Nitro Boost - Via Login", "emoji": "💎", "items": "• Nitro Boost 1 Bulan - HABIS (Harga Asli Rp 20.000)\n• Nitro Boost 3 Bulan - Rp 35.000"},
    "robloxplus": {"title": "Roblox Plus", "emoji": "➕", "items": "• Roblox Plus - Chat Admin Untuk Harga\n• Fast & Aman"},
    "offsale": {"title": "Item Offsale", "emoji": "🔥", "items": "• [BEST SELLER]\n• Evil Clown Mask - Rp 130.000\n• Delinquent Demon - Rp 230.000\n• Doggy Backpack - Rp 75.000\n• Flaming Hot Chip Head - Rp 105.000\n• Sparkling Robux Shades - Rp 80.000\n• [CATALOG]\n• Knife Crown - Rp 45.000\n• Mardi Gras Steampunk Mask - Rp 70.000\n• Cyberpunk Wolf Hat - Rp 120.000\n• Hungry Orca - Rp 40.000\n• Raven Hunter Hood - Rp 50.000\n• Void Sheep Shoulder Pet - Rp 30.000\n• Clutch Missile Launcher - Rp 45.000\n• Arsenal Bundle - Rp 160.000\n• Freaky Ply Face - Rp 25.000\n• Virtual Nomad Bundle - Rp 30.000\n• World Zero Void Sheep Bundle - Rp 75.000\n• Tech Head Hat - Rp 150.000\n• Futuristic Mech Sled - Rp 70.000\n• Tiki Shoulder Buddy - Rp 125.000\n• Irradiated Sea Monster Hood - Rp 170.000\n• Plasma Wings - Rp 370.000\n• Horus Wings - Rp 420.000\n• Quartz Bird - Rp 430.000\n• Exclusive Bananadier Skin - Rp 450.000\n• Ravenous Witch Hat - Rp 820.000\n• [PREMIUM]\n• Snow Covered Ice Wings - Rp 650.000\n• Blue Steel Mohawk Helmet - Rp 630.000\n• Anubis Headdress - Rp 630.000\n• Lion Sallet - Rp 635.000\n• The Horse Fair Horse - Rp 630.000\n• Coconut Pauldrons - Rp 950.000\n• Hovering UFO - Rp 1.100.000\n• Peanut Butter and Jelly Hat - Rp 1.650.000\n• Bubbler Headphones - Rp 3.500.000"},
    "limited": {"title": "Item Limited 8-BIT", "emoji": "🎮", "items": "• Royal Crown - Rp 2.300.000\n• Hp Bar - Rp 850.000\n• Tabby Cat - Rp 750.000\n• Extra - Rp 700.000\n• Coin - Rp 700.000\n• ALL ITEM CLEAN, BERGARANSI - READY"},
    "jasabot": {"title": "Jasa Buat Bot", "emoji": "🤖", "items": "• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000\n• GOD - Rp 500.000"},
    "jasasetup": {"title": "Jasa Setup DC", "emoji": "⚙️", "items": "• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000"},
    "perbaikidc": {"title": "Perbaiki DC Dan Tambah Sistem", "emoji": "🛠️", "items": "• [PERBAIKI]\n• Perbaiki Biasa - Rp 15.000\n• Perbaiki Susah - Rp 50.000\n• [TAMBAH SISTEM]\n• Tambah Simple - Rp 15.000\n• Tambah Sedang - Rp 30.000\n• Tambah Banyak - Rp 50.000"},
}

def load_pl():
    try:
        d = json.load(open(PL_FILE))
        if not isinstance(d, dict) or len(d) == 0:
            raise ValueError("pricelist kosong")
        fixed = {}
        for k, v in d.items():
            if not isinstance(v, dict): continue
            fixed[k] = {"title": v.get("title") or k.upper(), "emoji": v.get("emoji") or "🎫", "items": v.get("items") or "• Barang baru - Rp 0"}
        return fixed
    except Exception as e:
        log_error("LOAD_PL", e)
        try: json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
        except: pass
        return PRICELIST_DEFAULT
def save_pl(d):
    try: json.dump(d, open(PL_FILE,"w"), indent=2)
    except Exception as e: log_error("SAVE_PL", e)
if not os.path.exists(PL_FILE):
    try: json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"))
    except: pass
if not os.path.exists(EMOJI_FILE):
    try: json.dump(EMOJI_DEFAULT, open(EMOJI_FILE,"w"))
    except: pass
def load_counter():
    try: return json.load(open(TICKET_FILE))["count"]
    except: return 0
def save_counter(n):
    try: json.dump({"count": n}, open(TICKET_FILE,"w"))
    except Exception as e: log_error("SAVE_TICKET_COUNTER", e)
def get_next_ticket_number():
    try:
        n = load_counter() + 1; save_counter(n); return n
    except: return 1
def load_vouch_counter():
    try: return json.load(open(VOUCH_FILE))["count"]
    except: return 0
def save_vouch_counter(n):
    try: json.dump({"count": n}, open(VOUCH_FILE,"w"))
    except: pass
def get_next_vouch_number():
    n = load_vouch_counter() + 1; save_vouch_counter(n); return n
def load_rep_counter():
    try: return json.load(open(REPUTATION_FILE))["count"]
    except: return 0
def save_rep_counter(n):
    try: json.dump({"count": n}, open(REPUTATION_FILE,"w"))
    except: pass
def get_next_rep_number():
    n = load_rep_counter() + 1; save_rep_counter(n); return n

ticket_data = {}

def make_vouch_embed(vouch_num, buyer_mention, produk_full, rating, ulasan, seller_name, ticket_id_str):
    try:
        stars = E("vouch_star") * max(1, min(5, rating))
        e = discord.Embed(title=f"{E('vouch')} Vouch #{vouch_num}", description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('buyer')} **Pelanggan:** {buyer_mention}\n{E('produk')} **Layanan Produk:** `{produk_full}`\n{E('vouch_star')} **Rating:** {stars} `( {rating} / 5 )`\n{E('thanks')} **Ulasan:** `{ulasan}`\n{E('claim')} **Seller / Staff:** `{seller_name}`\n{E('testi')} **ID Tiket:** `{ticket_id_str}`\n\n━━━━━━━━━━━━━━━━━━━━━━", color=PINK)
        if VOUCH_BANNER_URL: e.set_image(url=VOUCH_BANNER_URL)
        e.set_footer(text="MIPI STORE")
        return e
    except Exception as e:
        log_error("MAKE_VOUCH_EMBED", e)
        return discord.Embed(title=f"Vouch #{vouch_num}", description=f"{buyer_mention} - {produk_full}", color=PINK)

def make_reputation_embed(rep_num, buyer_mention, produk, nominal, tanggal_str):
    try:
        e = discord.Embed(title=f"{E('reputation')} PESANAN SELESAI", description=("━━━━━━━━━━━━━━━━━━━━━━\n\n" f"{E('testi')} **No Testi:** `#{rep_num}`\n" f"{E('buyer')} **Pembeli:** {buyer_mention}\n" f"{E('produk')} **Produk:** `{produk}`\n" f"{E('nominal')} **Nominal:** `{nominal}`\n" f"{E('tanggal')} **Tanggal:** `{tanggal_str}`\n" f"{E('status')} **Status:** `Done`\n\n" "━━━━━━━━━━━━━━━━━━━━━━\n\n" f"{E('thanks')} *Terima kasih sudah membeli dan mempercayai toko kami!*"), color=PINK)
        if REPUTATION_BANNER_URL: e.set_image(url=REPUTATION_BANNER_URL)
        e.set_footer(text="MIPI STORE")
        return e
    except Exception as e:
        log_error("MAKE_REP_EMBED", e)
        return discord.Embed(title="PESANAN SELESAI", description=f"{buyer_mention} - {produk}", color=PINK)

def make_ticket_panel_embed():
    return discord.Embed(title=f"{E('ticket')} PUSAT TIKET • MIPI\nSTORE", description=("━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" "Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan\n" "transaksi resmi **MIPI STORE**.\n\n" "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" "🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*"), color=DARK)

def make_topsultan_embed():
    e = discord.Embed(title="👑 TOP SULTAN • MIPI STORE", description="**Daftar Sultan Teratas MIPI STORE!**\n\n🥇 **#1 -** ...\n🥈 **#2 -** ...\n🥉 **#3 -** ...\n\n-# *• Terima kasih sudah jadi sultan di MIPI STORE!*", color=PINK)
    if TOPSULTAN_BANNER_URL: e.set_image(url=TOPSULTAN_BANNER_URL)
    return e

def make_panel_pricelist_embed():
    return discord.Embed(title="⚙️ PANEL PRICELIST • MIPI STORE", description="Halo Raf! Mau ngapain?\n\n✏️ **Edit Harga** - Ganti harga barang\n➕ **Tambah Jualan** - Tambah barang baru\n📁 **Tambah Kategori** - Bikin kategori baru + emoji nitro\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)
def make_panel_emoji_embed():
    return discord.Embed(title="😍 PANEL EMOJI • MIPI STORE", description="Halo Raf! Mau ganti emoji yang mana?\n\n🎫 **Emoji Ticket**\n🏷️ **Emoji Pricelist**\n📌 **Emoji Vouch**\n⭐ **Emoji Reputation**\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)

@bot.command(name="ping")
async def ping_prefix(ctx):
    try: await ctx.send(f"Pong! Bot nyala ✅ | ID lu: `{ctx.author.id}` | Admin? {is_admin_ctx(ctx)}")
    except Exception as e: log_error("PING", e)
@bot.command(name="id")
async def id_prefix(ctx):
    try: await ctx.send(f"ID lu: `{ctx.author.id}`")
    except Exception as e: log_error("ID", e)

@bot.command(name="reset-pricelist")
async def reset_pl_cmd(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
        await ctx.send("✅ Pricelist udah di reset!")
    except Exception as e:
        log_error("RESET_PL", e)
        await ctx.send("❌ Gagal reset!", delete_after=5)

@bot.command(name="topsultan")
async def topsultan_prefix(ctx):
    try:
        await ctx.send(embed=make_topsultan_embed())
        await safe_delete_message(ctx.message)
    except Exception as e: log_error("TOPSULTAN", e)

@bot.command(name="vouch")
async def vouch_prefix(ctx, user: discord.Member = None, produk: str = "Payout (20Kx)", rating: int = 5, *, ulasan: str = "Fast & Aman"):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
        if user is None: return await ctx.send("Cara pake: `!vouch @buyer Payout (20Kx) 5 Fast banget`")
        rating = max(1, min(5, rating))
        num = get_next_vouch_number()
        e = make_vouch_embed(num, user.mention, produk, rating, ulasan, "MIPI STORE", f"#MIPI-{num}")
        vouch_ch = bot.get_channel(VOUCH_CHANNEL_ID)
        if vouch_ch is None:
            try: vouch_ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
            except: vouch_ch = None
        if vouch_ch:
            await vouch_ch.send(embed=e)
            await ctx.send(f"✅ Vouch untuk {user.mention} berhasil di kirim ke {vouch_ch.mention}!")
        else: await ctx.send(embed=e)
    except Exception as e:
        log_error("VOUCH_PREFIX", e)
        await ctx.send("❌ Error vouch!", delete_after=5)

@app_commands.command(name="vouch", description="Buat Vouch Manual (Admin)")
@app_commands.describe(user="Tag pembeli", produk="Contoh: Payout (20Kx)", rating="Rating 1-5", ulasan="Ulasan buyer")
async def vouch_slash(i: discord.Interaction, user: discord.Member, produk: str = "Payout (20Kx)", rating: int = 5, ulasan: str = "Fast & Aman"):
    try:
        await i.response.defer(ephemeral=True)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        rating = max(1, min(5, rating))
        num = get_next_vouch_number()
        e = make_vouch_embed(num, user.mention, produk, rating, ulasan, "MIPI STORE", f"#MIPI-{num}")
        vouch_ch = bot.get_channel(VOUCH_CHANNEL_ID)
        if vouch_ch is None:
            try: vouch_ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
            except: vouch_ch = None
        if vouch_ch:
            await vouch_ch.send(embed=e)
            await i.followup.send(f"✅ Vouch untuk {user.mention} berhasil!", ephemeral=True)
        else: await i.followup.send(embed=e, ephemeral=True)
    except Exception as e:
        log_error("VOUCH_SLASH", e)
        await safe_send_interaction(i, content="❌ Error vouch!", ephemeral=True)
bot.tree.add_command(vouch_slash)

class TicketFormModal(discord.ui.Modal, title="Formulir Pemesanan Tiket"):
    jenis = discord.ui.TextInput(label="Jenis Produk", placeholder="Contoh: Nitro Boost", required=True, max_length=100)
    jumlah = discord.ui.TextInput(label="Jumlah Produk", placeholder="1", default="1", required=True, max_length=10)
    catatan = discord.ui.TextInput(label="Catatan Tambahan", placeholder="Tuliskan catatan tambahan jika ada...", required=False, style=discord.TextStyle.paragraph, max_length=1000)
    async def on_submit(self, i: discord.Interaction):
        try: await create_ticket_new(i, self.jenis.value, self.jumlah.value, self.catatan.value)
        except Exception as e:
            log_error("TICKET_MODAL", e)
            await safe_send_interaction(i, content="❌ Gagal bikin tiket!", ephemeral=True)
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="ticket_open_new")
    async def open_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("TICKET_OPEN", e)
class DoneModal(discord.ui.Modal, title="✅ Pesanan Selesai - Reputation"):
    produk = discord.ui.TextInput(label="Produk", placeholder="Contoh: Payout (20Kx)", required=True, max_length=100)
    nominal = discord.ui.TextInput(label="Nominal", placeholder="Contoh: 2300000", required=True, max_length=50)
    link_foto = discord.ui.TextInput(label="Link Foto Bukti", placeholder="Paste link foto bukti disini", required=True, max_length=500)
    async def on_submit(self, i: discord.Interaction):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
            raw_nom = self.nominal.value.replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "").replace(" ", "").strip()
            try:
                nominal_int = int(raw_nom)
                nominal_str = f"{nominal_int:,}".replace(",", ".")
            except: nominal_str = self.nominal.value
            data["rep_produk"] = self.produk.value
            data["rep_nominal"] = nominal_str
            data["rep_link_foto"] = self.link_foto.value.strip()
            await i.response.send_message(f"✅ Produk: **{self.produk.value}**\n✅ Nominal: **{nominal_str}**\n✅ Link Foto: **Udah di isi!**\n\nLangsung kirim reputation ya...", ephemeral=False)
            await send_reputation_and_close(i.channel, i.user, [], link_foto=data["rep_link_foto"])
        except Exception as e:
            log_error("DONE_MODAL", e)
            await safe_send_interaction(i, content="❌ Error done!", ephemeral=True)
async def send_reputation_and_close(channel, closer, attachments, link_foto=""):
    try:
        data = ticket_data.get(channel.id)
        if not data: return
        rep_num = get_next_rep_number()
        tanggal_str = datetime.now().strftime("%m/%d/%y")
        e = make_reputation_embed(rep_num, f"<@{data['user']}>", data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"), tanggal_str)
        if link_foto: e.set_image(url=link_foto)
        rep_ch = bot.get_channel(REPUTATION_CHANNEL_ID)
        if rep_ch is None:
            try: rep_ch = await bot.fetch_channel(REPUTATION_CHANNEL_ID)
            except: rep_ch = None
        if rep_ch: await rep_ch.send(embed=e)
        now = datetime.now()
        dur = now - data["created"]
        jam = int(dur.total_seconds() // 3600); menit = int((dur.total_seconds() % 3600)//60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch = None
        if log_ch:
            le = discord.Embed(title=f"🎫 LOG TIKET • #MIPI-{data['num']}", color=BLUE_BAR)
            le.add_field(name="🔹 Informasi Tiket", value="\u200b", inline=False)
            le.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False)
            le.add_field(name="Ditutup Oleh", value=f"{closer.mention}", inline=False)
            le.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False)
            le.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False)
            le.add_field(name="Durasi Layanan", value=f"`{jam} Jam {menit} Menit`", inline=False)
            le.add_field(name="➕ Detail Pesanan", value="\u200b", inline=False)
            le.add_field(name="Produk", value=f"`{data.get('rep_produk', data['jenis'])}`", inline=False)
            le.add_field(name="Jumlah", value=f"`{data['jumlah']}`", inline=False)
            le.add_field(name="Total Transaksi", value=f"`Rp {data.get('rep_nominal','0')}`", inline=False)
            le.add_field(name="Catatan", value=f"`{data['catatan'] or '-'}`", inline=False)
            await log_ch.send(embed=le)
        await channel.send(f"✅ Reputation **#{rep_num}** berhasil di kirim!\n🔒 Tiket ditutup, menghapus channel dalam 5 detik...")
        await asyncio.sleep(5)
        try: await channel.delete()
        except: pass
    except Exception as e: log_error("SEND_REP_CLOSE", e)
async def close_ticket_logic(i: discord.Interaction, data: dict):
    try:
        try:
            if not i.response.is_done(): await i.response.defer(ephemeral=True)
        except: pass
        now = datetime.now()
        dur = now - data["created"]
        jam = int(dur.total_seconds() // 3600); menit = int((dur.total_seconds() % 3600)//60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch = None
        if log_ch:
            e = discord.Embed(title=f"🎫 LOG TIKET • #MIPI-{data['num']}", color=BLUE_BAR)
            e.add_field(name="🔹 Informasi Tiket", value="\u200b", inline=False)
            e.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False)
            e.add_field(name="Ditutup Oleh", value=f"{i.user.mention}", inline=False)
            e.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False)
            e.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False)
            e.add_field(name="Durasi Layanan", value=f"`{jam} Jam {menit} Menit`", inline=False)
            e.add_field(name="➕ Detail Pesanan", value="\u200b", inline=False)
            e.add_field(name="Produk", value=f"`{data['jenis']}`", inline=False)
            e.add_field(name="Jumlah", value=f"`{data['jumlah']}`", inline=False)
            e.add_field(name="Total Transaksi", value=f"`Rp 0`", inline=False)
            e.add_field(name="Catatan", value=f"`{data['catatan'] or '-'}`", inline=False)
            await log_ch.send(embed=e)
        await i.channel.send("🔒 Tiket ditutup, menghapus channel dalam 5 detik...")
        await asyncio.sleep(5)
        try: await i.channel.delete()
        except: pass
    except Exception as e: log_error("CLOSE_TICKET", e)
class TicketControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket", style=discord.ButtonStyle.secondary, emoji="🔒", custom_id="ticket_close_new")
    async def close_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
            await i.response.defer(ephemeral=True)
            await close_ticket_logic(i, data)
        except Exception as e: log_error("TICKET_CLOSE_BTN", e)
    @discord.ui.button(label="Klaim Tiket", style=discord.ButtonStyle.primary, emoji="🛡️", custom_id="ticket_claim_new")
    async def claim_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_slash(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
            if data.get("claimed_by"): return await i.response.send_message(f"❌ Udah di klaim sama <@{data['claimed_by']}>!", ephemeral=True)
            data["claimed_by"] = i.user.id
            data["claimed_by_name"] = i.user.display_name
            b.label = f"Diklaim: {i.user.display_name}"
            b.disabled = True
            await i.response.send_message(f"🛡️ Ticket di klaim oleh {i.user.mention}!", ephemeral=False)
            try: await i.message.edit(view=self)
            except: pass
        except Exception as e: log_error("TICKET_CLAIM", e)
    @discord.ui.button(label="Done", style=discord.ButtonStyle.success, emoji="✅", custom_id="ticket_done_new")
    async def done_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_slash(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
            await i.response.send_modal(DoneModal())
        except Exception as e: log_error("TICKET_DONE", e)
async def create_ticket_new(i, jenis, jumlah, catatan):
    try:
        await i.response.defer(ephemeral=True)
        g = i.guild
        cat = discord.utils.get(g.categories, name="TICKET")
        if not cat: cat = await g.create_category("TICKET")
        num = get_next_ticket_number()
        ch = await g.create_text_channel(f"ticket-{num}", category=cat)
        await ch.set_permissions(g.default_role, view_channel=False)
        await ch.set_permissions(i.user, view_channel=True, send_messages=True, read_message_history=True)
        ticket_data[ch.id] = {"num": num, "user": i.user.id, "jenis": jenis, "jumlah": jumlah, "catatan": catatan, "created": datetime.now(), "total": 0, "claimed_by": None, "claimed_by_name": None}
        e = discord.Embed(title=f"{E('ticket')} Tiket #MIPI-{num}", description=f"Halo {i.user.mention}, staff kami akan segera melayani pesanan Anda.\n\n✨ **Jenis Produk:** `{jenis}`\n✨ **Jumlah Produk:** `{jumlah}`\n**Catatan Tambahan:**\n> {catatan if catatan else '-'}\n", color=PINK)
        if TICKET_BANNER_URL: e.set_image(url=TICKET_BANNER_URL)
        e.set_footer(text=f"Tiket ID: MIPI-{num} | Pembuat: {i.user.name}")
        e.timestamp = datetime.now()
        await ch.send(content=f"🔔 {i.user.mention} membuka tiket!", embed=e, view=TicketControlView())
        await i.followup.send(f"✅ Tiket kamu dibuat! {ch.mention}", ephemeral=True)
    except Exception as e:
        log_error("CREATE_TICKET", e)
        await safe_send_interaction(i, content="❌ Gagal bikin tiket, coba lagi!", ephemeral=True)
@bot.command(name="ticket", aliases=["tiket", "tickett"])
async def ticket_prefix(ctx):
    try:
        await ctx.send(embed=make_ticket_panel_embed(), view=TicketView())
        await safe_delete_message(ctx.message)
    except Exception as e: log_error("TICKET_PREFIX", e)
@app_commands.command(name="ticket", description="Kirim Panel Ticket MIPI STORE")
async def ticket_slash(i: discord.Interaction):
    try:
        await i.response.defer(ephemeral=False)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        await i.followup.send(embed=make_ticket_panel_embed(), view=TicketView())
    except Exception as e:
        log_error("TICKET_SLASH", e)
        await safe_send_interaction(i, content="❌ Error ticket!", ephemeral=True)
bot.tree.add_command(ticket_slash)

# ===== PRICELIST - DROPDOWN DI DALAM! + ANTI ERROR! =====
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d = load_pl()
        options = []
        for k, v in d.items():
            options.append(discord.SelectOption(label=v.get("title", k.upper())[:100], value=k, description="Klik buat liat harga"))
        super().__init__(placeholder="Pilih Kategori Produk (Robux / Akun)", options=options, custom_id="pl_select_v2")
    async def callback(self, i: discord.Interaction):
        try:
            d = load_pl()[self.values[0]]
            e = discord.Embed(title=f"{d.get('emoji','🎫')} {d.get('title','')} • MIPI STORE", description=f"{d.get('items','')}\n\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*\n-# *• Fast & Aman • MIPI STORE*", color=DARK)
            if PRICELIST_BANNER_URL: e.set_image(url=PRICELIST_BANNER_URL)
            await i.response.send_message(embed=e, ephemeral=True)
        except Exception as e:
            log_error("PRICELIST_SELECT", e)
            await safe_send_interaction(i, content="❌ Gagal liat harga, coba lagi!", ephemeral=True)

def make_pricelist_layout():
    d = load_pl()
    list_kategori = ""
    for k, v in d.items():
        list_kategori += f"• {v.get('emoji','🎫')} {v.get('title',k.upper())}\n"
    text = (
        f"# 🏷️ DAFTAR HARGA ROBUX • MIPI STORE\n"
        f"**Silakan pilih kategori produk pada menu dropdown di bawah:**\n"
        f"{list_kategori}\n"
        f"-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*\n"
        f"-# *• Rincian harga akan muncul secara privat (mode dismiss message).*"
    )
    layout = discord.ui.LayoutView()
    container = discord.ui.Container(accent_color=DARK)
    container.add_item(discord.ui.TextDisplay(text))
    if PRICELIST_BANNER_URL:
        container.add_item(discord.ui.MediaGallery(discord.MediaGalleryItem(media=PRICELIST_BANNER_URL)))
    container.add_item(discord.ui.Separator(spacing=discord.SeparatorSpacing.small))
    container.add_item(discord.ui.ActionRow(PricelistSelect()))
    layout.add_item(container)
    return layout

def make_pricelist_embed_fallback():
    d = load_pl()
    list_kategori = ""
    for k, v in d.items():
        list_kategori += f"• {v.get('emoji','🎫')} {v.get('title',k.upper())}\n"
    e = discord.Embed(title="🏷️ DAFTAR HARGA ROBUX • MIPI STORE", description=f"**Silakan pilih kategori produk pada menu dropdown di bawah:**\n{list_kategori}\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*\n-# *• Rincian harga akan muncul secara privat (mode dismiss message).*", color=DARK)
    if PRICELIST_BANNER_URL: e.set_image(url=PRICELIST_BANNER_URL)
    return e

class PricelistViewFallback(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PricelistSelect())

@bot.command(name="pricelist", aliases=["priclist", "pricelistt", "pl"])
async def pricelist_prefix(ctx):
    try:
        await ctx.send(view=make_pricelist_layout())
    except Exception as e:
        log_error("PRICELIST_PREFIX_LAYOUT", e)
        try: await ctx.send(embed=make_pricelist_embed_fallback(), view=PricelistViewFallback())
        except Exception as e2: log_error("PRICELIST_PREFIX_FALLBACK", e2)
    await safe_delete_message(ctx.message)

@app_commands.command(name="pricelist", description="Lihat Pricelist MIPI STORE")
async def pricelist_slash(i: discord.Interaction):
    try:
        await i.response.send_message(view=make_pricelist_layout())
    except Exception as e:
        log_error("PRICELIST_SLASH_LAYOUT", e)
        try:
            if not i.response.is_done():
                await i.response.send_message(embed=make_pricelist_embed_fallback(), view=PricelistViewFallback())
            else:
                await i.followup.send(embed=make_pricelist_embed_fallback(), view=PricelistViewFallback())
        except Exception as e2: log_error("PRICELIST_SLASH_FALLBACK", e2)
bot.tree.add_command(pricelist_slash)

class EditHargaModal(discord.ui.Modal, title="✏️ Edit Harga"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / payout / serverboost / nitro / robloxplus / offsale / limited / jasabot / jasasetup / perbaikidc", required=True)
    nama = discord.ui.TextInput(label="Nama Item", placeholder="Contoh: 100 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga Baru", placeholder="Contoh: Rp 14.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d:
                lines = d[k].get("items", "").split("\n")
                new = [f"• {self.nama.value} - {self.harga.value}" if self.nama.value.lower() in l.lower() else l for l in lines]
                d[k]["items"] = "\n".join(new); save_pl(d)
                await i.response.send_message(f"✅ {self.nama.value} di {k} jadi {self.harga.value}!", ephemeral=True)
            else: await i.response.send_message("❌ Kategori gak ketemu!", ephemeral=True)
        except Exception as e: log_error("EDIT_HARGA", e)
class TambahJualanModal(discord.ui.Modal, title="➕ Tambah Jualan"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / payout / serverboost / nitro / robloxplus / offsale / limited / jasabot / jasasetup / perbaikidc", required=True)
    nama = discord.ui.TextInput(label="Nama Barang", placeholder="Contoh: 2000 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga", placeholder="Contoh: Rp 260.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d:
                d[k]["items"] = d[k].get("items", "") + f"\n• {self.nama.value} - {self.harga.value}"; save_pl(d)
                await i.response.send_message(f"✅ Berhasil tambah {self.nama.value} - {self.harga.value} ke {k}!", ephemeral=True)
        except Exception as e: log_error("TAMBAH_JUALAN", e)
class TambahKategoriModal(discord.ui.Modal, title="📁 Tambah Kategori Baru"):
    nama = discord.ui.TextInput(label="Nama Kategori (huruf kecil, tanpa spasi)", placeholder="Contoh: akun", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro", placeholder="Paste <:mipi:123456789> disini", required=True)
    judul = discord.ui.TextInput(label="Judul Tampil", placeholder="Contoh: AKUN ROBLOX", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.nama.value.lower().replace(" ","_")
            d[k] = {"title": self.judul.value, "emoji": self.emoji.value, "items": "• Barang baru - Rp 0"}
            save_pl(d)
            await i.response.send_message(f"✅ Kategori baru {self.judul.value} {self.emoji.value} berhasil dibuat!", ephemeral=True)
        except Exception as e: log_error("TAMBAH_KATEGORI", e)
class PanelPricelistView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Edit Harga", style=discord.ButtonStyle.primary, emoji="✏️", custom_id="pl_edit_harga_new")
    async def e1(self, i, b):
        try: await i.response.send_modal(EditHargaModal())
        except Exception as e: log_error("PANEL_EDIT", e)
    @discord.ui.button(label="Tambah Jualan", style=discord.ButtonStyle.success, emoji="➕", custom_id="pl_tambah_new")
    async def e2(self, i, b):
        try: await i.response.send_modal(TambahJualanModal())
        except Exception as e: log_error("PANEL_TAMBAH", e)
    @discord.ui.button(label="Tambah Kategori", style=discord.ButtonStyle.primary, emoji="📁", custom_id="pl_kategori_new")
    async def e4(self, i, b):
        try: await i.response.send_modal(TambahKategoriModal())
        except Exception as e: log_error("PANEL_KATEGORI", e)
@bot.command(name="panel-pricelist", aliases=["panelharga", "harga"])
async def panel_pl_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
        await ctx.send(embed=make_panel_pricelist_embed(), view=PanelPricelistView())
        await safe_delete_message(ctx.message)
    except Exception as e: log_error("PANEL_PL_PREFIX", e)
@app_commands.command(name="panel-pricelist", description="Panel Admin Pricelist - Ganti Harga!")
async def panel_pl_slash(i: discord.Interaction):
    try:
        await i.response.defer(ephemeral=True)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        await i.followup.send(embed=make_panel_pricelist_embed(), view=PanelPricelistView(), ephemeral=True)
    except Exception as e:
        log_error("PANEL_PL_SLASH", e)
        await safe_send_interaction(i, content="❌ Error panel!", ephemeral=True)
bot.tree.add_command(panel_pl_slash)

class GantiEmojiSistemModal(discord.ui.Modal, title="😍 Ganti Emoji Sistem"):
    def __init__(self, key: str, label: str):
        super().__init__()
        self.key = key
        self.emoji_input = discord.ui.TextInput(label=f"Emoji Baru Buat {label}", placeholder="Paste <:mipi:123456789> disini", required=True)
        self.add_item(self.emoji_input)
    async def on_submit(self, i: discord.Interaction):
        try:
            d = load_emoji(); d[self.key] = self.emoji_input.value.strip(); save_emoji(d)
            await i.response.send_message(f"✅ Emoji {self.key} berhasil diganti jadi {self.emoji_input.value}!", ephemeral=True)
        except Exception as e: log_error("GANTI_EMOJI", e)
class GantiEmojiKategoriModal(discord.ui.Modal, title="😍 Ganti Emoji Kategori Pricelist"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / payout / serverboost / nitro / robloxplus / offsale / limited / jasabot / jasasetup / perbaikidc", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro Baru", placeholder="Paste <:mipi:123456789> disini", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d:
                d[k]["emoji"] = self.emoji.value; save_pl(d)
                await i.response.send_message(f"✅ Emoji kategori {k} diganti jadi {self.emoji.value}!", ephemeral=True)
            else: await i.response.send_message("❌ Kategori gak ketemu!", ephemeral=True)
        except Exception as e: log_error("GANTI_EMOJI_KAT", e)
class PanelEmojiView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Emoji Ticket", style=discord.ButtonStyle.primary, emoji="🎫", custom_id="emoji_ticket")
    async def b1(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("ticket", "Ticket"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Pricelist", style=discord.ButtonStyle.primary, emoji="🏷️", custom_id="emoji_pricelist")
    async def b2(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("pricelist", "Pricelist"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Vouch", style=discord.ButtonStyle.primary, emoji="📌", custom_id="emoji_vouch")
    async def b3(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("vouch", "Vouch"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Reputation", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="emoji_rep")
    async def b4(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("reputation", "Reputation"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Bintang", style=discord.ButtonStyle.secondary, emoji="⭐", custom_id="emoji_star")
    async def b5(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("vouch_star", "Bintang Rating"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Pembeli", style=discord.ButtonStyle.secondary, emoji="👤", custom_id="emoji_buyer")
    async def b6(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("buyer", "Pembeli"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Produk", style=discord.ButtonStyle.secondary, emoji="➕", custom_id="emoji_produk")
    async def b7(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("produk", "Produk"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Nominal", style=discord.ButtonStyle.secondary, emoji="🪙", custom_id="emoji_nominal")
    async def b8(self, i, b):
        try: await i.response.send_modal(GantiEmojiSistemModal("nominal", "Nominal"))
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Emoji Kategori Pricelist", style=discord.ButtonStyle.success, emoji="😍", custom_id="emoji_kategori")
    async def b9(self, i, b):
        try: await i.response.send_modal(GantiEmojiKategoriModal())
        except Exception as e: log_error("EMOJI_BTN", e)
    @discord.ui.button(label="Lihat Semua Emoji", style=discord.ButtonStyle.secondary, emoji="👀", custom_id="emoji_lihat")
    async def b10(self, i, b):
        try:
            d = load_emoji()
            txt = "\n".join([f"{v} = `{k}`" for k, v in d.items()])
            await i.response.send_message(embed=discord.Embed(title="👀 Semua Emoji Saat Ini • MIPI STORE", description=txt, color=PINK), ephemeral=True)
        except Exception as e: log_error("EMOJI_LIHAT", e)
@bot.command(name="panel-emoji", aliases=["panelemoji", "emoji"])
async def panel_emoji_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
        await ctx.send(embed=make_panel_emoji_embed(), view=PanelEmojiView())
        await safe_delete_message(ctx.message)
    except Exception as e: log_error("PANEL_EMOJI_PREFIX", e)
@app_commands.command(name="panel-emoji", description="Panel Ganti Semua Emoji Jadi Nitro!")
async def panel_emoji_slash(i: discord.Interaction):
    try:
        await i.response.defer(ephemeral=True)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        await i.followup.send(embed=make_panel_emoji_embed(), view=PanelEmojiView(), ephemeral=True)
    except Exception as e:
        log_error("PANEL_EMOJI_SLASH", e)
        await safe_send_interaction(i, content="❌ Error panel emoji!", ephemeral=True)
bot.tree.add_command(panel_emoji_slash)

@bot.event
async def on_ready():
    try:
        bot.add_view(TicketView())
        bot.add_view(TicketControlView())
        bot.add_view(PanelPricelistView())
        bot.add_view(PanelEmojiView())
        print(f"✅ Bot online sebagai {bot.user}")
        try:
            synced = await bot.tree.sync()
            print(f"✅ Sync {len(synced)} slash commands!")
        except Exception as e:
            log_error("SYNC", e)
    except Exception as e: log_error("ON_READY", e)

# ===== ANTI CRASH TOTAL - Kalo bot mati, langsung ketauan! =====
if __name__ == "__main__":
    try:
        if not TOKEN:
            print("❌ DISCORD_TOKEN GAK KETEMU DI RAILWAY! Cek Variables!")
        else:
            print("🚀 MIPI STORE Bot Starting...")
            bot.run(TOKEN)
    except Exception as e:
        log_error("BOT_RUN", e)
        print("❌ Bot crash, tapi udah gue catet errornya di atas!")
