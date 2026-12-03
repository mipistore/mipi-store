import discord
from discord.ext import commands
from discord import app_commands
import asyncio
import json
import os
from datetime import datetime

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== SETTING MIPI STORE =====
ADMIN_IDS = [123456789012345678]  # GANTI SAMA ID LU! Ketik !id di Discord buat liat ID lu!
LOG_CHANNEL_ID = 1577221997166067754
VOUCH_CHANNEL_ID = 1561769924085686384
REPUTATION_CHANNEL_ID = 1577220129840955422
VOUCH_BANNER_URL = ""
TICKET_BANNER_URL = ""
REPUTATION_BANNER_URL = ""
PRICELIST_BANNER_URL = ""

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
    except:
        json.dump(EMOJI_DEFAULT, open(EMOJI_FILE,"w"), indent=2)
        return EMOJI_DEFAULT
def save_emoji(d): json.dump(d, open(EMOJI_FILE,"w"), indent=2)
def E(key): return load_emoji().get(key, EMOJI_DEFAULT.get(key, "✨"))

# ===== PRICELIST LENGKAP - 12 KATEGORI, 60+ JUALAN! =====
PRICELIST_DEFAULT = {
    "send": {"title": "ROBUX SEND", "emoji": "💸", "items": "• 50 Robux - Rp 8.000\n• 100 Robux - Rp 15.000\n• 200 Robux - Rp 29.000\n• 300 Robux - Rp 43.000\n• 500 Robux - Rp 70.000\n• 800 Robux - Rp 110.000\n• 1000 Robux - Rp 135.000\n• 2000 Robux - Rp 265.000\n• 5000 Robux - Rp 650.000\n• 10000 Robux - Rp 1.280.000"},
    "vilog": {"title": "ROBUX VILOG", "emoji": "🎥", "items": "• 50 Robux - Rp 7.000\n• 100 Robux - Rp 13.000\n• 200 Robux - Rp 25.000\n• 300 Robux - Rp 37.000\n• 500 Robux - Rp 62.000\n• 800 Robux - Rp 98.000\n• 1000 Robux - Rp 120.000\n• 2000 Robux - Rp 235.000\n• 5000 Robux - Rp 580.000\n• 10000 Robux - Rp 1.150.000"},
    "payout": {"title": "ROBUX PAYOUT", "emoji": "💰", "items": "• 100 Robux - Rp 11.000\n• 200 Robux - Rp 22.000\n• 500 Robux - Rp 55.000\n• 1000 Robux - Rp 110.000\n• 2000 Robux - Rp 218.000\n• 5000 Robux - Rp 540.000\n• 10000 Robux - Rp 1.070.000\n• 20000 Robux - Rp 2.100.000"},
    "plus": {"title": "ROBLOX PLUS", "emoji": "➕", "items": "• Plus 1 Bulan - Rp 75.000\n• Plus 3 Bulan - Rp 210.000\n• Plus 6 Bulan - Rp 400.000\n• Plus 12 Bulan - Rp 750.000"},
    "nitro": {"title": "NITRO", "emoji": "💎", "items": "• Nitro Basic 1 Bulan - Rp 45.000\n• Nitro Basic 3 Bulan - Rp 125.000\n• Nitro Full 1 Bulan - Rp 95.000\n• Nitro Full 3 Bulan - Rp 270.000\n• Nitro Basic 1 Tahun - Rp 450.000\n• Nitro Full 1 Tahun - Rp 950.000"},
    "boost": {"title": "BOOST", "emoji": "🚀", "items": "• 1 Boost 1 Bulan - Rp 18.000\n• 3 Boost 1 Bulan - Rp 50.000\n• 7 Boost 1 Bulan - Rp 115.000\n• 14 Boost 1 Bulan - Rp 220.000\n• 14 Boost 3 Bulan - Rp 620.000"},
    "gamepass": {"title": "GAMEPASS / ITEM GAME", "emoji": "🎮", "items": "• Gamepass Blox Fruits - Rp 35.000\n• Gamepass Pet Sim 99 - Rp 30.000\n• Gamepass Brookhaven - Rp 25.000\n• Gamepass Blade Ball - Rp 28.000\n• Gamepass Custom - Cek Ticket!"},
    "akun": {"title": "AKUN ROBLOX", "emoji": "👤", "items": "• Akun Kosong + Email - Rp 10.000\n• Akun 13+ Verif - Rp 18.000\n• Akun Random Robux - Rp 25.000\n• Akun Full Verif + 2FA - Rp 30.000"},
    "offsale": {"title": "ITEM OFFSALE", "emoji": "🛒", "items": "• Offsale Murah - Rp 20.000+\n• Offsale Mid - Rp 100.000+\n• Offsale Rare - Rp 500.000+\n• Cek harga via Ticket!"},
    "limited": {"title": "ITEM LIMITED", "emoji": "👑", "items": "• Limited 10K RAP - Rp 150.000+\n• Limited 50K RAP - Rp 700.000+\n• Limited 100K RAP - Rp 1.400.000+\n• Cek harga via Ticket!"},
    "topup": {"title": "TOP UP GAME LAIN", "emoji": "💳", "items": "• Free Fire 70 DM - Rp 10.000\n• Free Fire 140 DM - Rp 20.000\n• ML 86 Diamond - Rp 20.000\n• ML 172 Diamond - Rp 40.000\n• PUBG 60 UC - Rp 15.000\n• Valorant 475 VP - Rp 45.000"},
    "jasa": {"title": "JASA / JOKI", "emoji": "🛠️", "items": "• Joki Blox Fruits - Rp 15.000 / Level\n• Joki Pet Sim 99 - Rp 20.000 / Jam\n• Jasa Bangun Map - Rp 50.000+\n• Jasa Script - Rp 100.000+\n• Jasa GFX - Rp 25.000 / Pcs"},
}

# ===== LOAD PRICELIST - ANTI RUSAK! UDAH DI FIX 'title'! =====
def load_pl():
    try:
        d = json.load(open(PL_FILE))
        fixed = {}
        for k, v in d.items():
            if not isinstance(v, dict):
                continue
            # PAKE .get BIAR GAK ERROR 'title' LAGI!
            title = v.get("title") or v.get("judul") or k.upper()
            emoji = v.get("emoji") or "🏷️"
            items = v.get("items") or v.get("harga") or "• Barang baru - Rp 0"
            fixed[k] = {"title": title, "emoji": emoji, "items": items}
        if fixed != d:
            json.dump(fixed, open(PL_FILE, "w"), indent=2)
        return fixed
    except:
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
        return PRICELIST_DEFAULT
def save_pl(d): json.dump(d, open(PL_FILE,"w"), indent=2)
if not os.path.exists(PL_FILE): json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"))
if not os.path.exists(EMOJI_FILE): json.dump(EMOJI_DEFAULT, open(EMOJI_FILE,"w"))
def load_counter():
    try: return json.load(open(TICKET_FILE))["count"]
    except: return 0
def save_counter(n): json.dump({"count": n}, open(TICKET_FILE,"w"))
def get_next_ticket_number():
    n = load_counter() + 1; save_counter(n); return n
def load_vouch_counter():
    try: return json.load(open(VOUCH_FILE))["count"]
    except: return 0
def save_vouch_counter(n): json.dump({"count": n}, open(VOUCH_FILE,"w"))
def get_next_vouch_number():
    n = load_vouch_counter() + 1; save_vouch_counter(n); return n
def load_rep_counter():
    try: return json.load(open(REPUTATION_FILE))["count"]
    except: return 0
def save_rep_counter(n): json.dump({"count": n}, open(REPUTATION_FILE,"w"))
def get_next_rep_number():
    n = load_rep_counter() + 1; save_rep_counter(n); return n

ticket_data = {}

def make_vouch_embed(vouch_num, buyer_mention, produk_full, rating, ulasan, seller_name, ticket_id_str):
    stars = E("vouch_star") * rating
    e = discord.Embed(title=f"{E('vouch')} Vouch #{vouch_num}", description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('buyer')} **Pelanggan:** {buyer_mention}\n{E('produk')} **Layanan Produk:** `{produk_full}`\n{E('vouch_star')} **Rating:** {stars} `( {rating} / 5 )`\n{E('thanks')} **Ulasan:** `{ulasan}`\n{E('claim')} **Seller / Staff:** `{seller_name}`\n{E('testi')} **ID Tiket:** `{ticket_id_str}`\n\n━━━━━━━━━━━━━━━━━━━━━━", color=PINK)
    if VOUCH_BANNER_URL: e.set_image(url=VOUCH_BANNER_URL)
    e.set_footer(text="MIPI STORE")
    return e

def make_reputation_embed(rep_num, buyer_mention, produk, nominal, tanggal_str):
    e = discord.Embed(title=f"{E('reputation')} PESANAN SELESAI", description=("━━━━━━━━━━━━━━━━━━━━━━\n\n" f"{E('testi')} **No Testi:** `#{rep_num}`\n" f"{E('buyer')} **Pembeli:** {buyer_mention}\n" f"{E('produk')} **Produk:** `{produk}`\n" f"{E('nominal')} **Nominal:** `{nominal}`\n" f"{E('tanggal')} **Tanggal:** `{tanggal_str}`\n" f"{E('status')} **Status:** `Done`\n\n" "━━━━━━━━━━━━━━━━━━━━━━\n\n" f"{E('thanks')} *Terima kasih sudah membeli dan mempercayai toko kami!*"), color=PINK)
    if REPUTATION_BANNER_URL: e.set_image(url=REPUTATION_BANNER_URL)
    e.set_footer(text="MIPI STORE")
    return e

def make_ticket_panel_embed():
    return discord.Embed(title=f"{E('ticket')} PUSAT TIKET • MIPI\nSTORE", description=("━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" "Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan\n" "transaksi resmi **MIPI STORE**.\n\n" "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" "🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*"), color=DARK)

def make_pricelist_embed():
    d = load_pl()
    e = discord.Embed(
        title=f"{E('pricelist')} DAFTAR HARGA • MIPI\nSTORE",
        description=(
            "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Selamat datang di **MIPI STORE**! 💎\n"
            "Semua harga di bawah sudah termasuk admin & garansi!\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        ),
        color=DARK
    )
    for k, v in d.items():
        title = v.get("title", k.upper())
        emoji = v.get("emoji", "🏷️")
        items = v.get("items", "• Barang baru - Rp 0")
        e.add_field(name=f"{emoji} {title}", value=f"{items}\n━━━━━━━━━━━━━━━━━━", inline=False)
    e.add_field(name="💳 PEMBAYARAN", value="• QRIS (All E-Wallet)\n• Dana / OVO / GoPay\n• Bank Transfer", inline=True)
    e.add_field(name="⚡ INFO", value="• Stock: Ready ✅\n• Proses: 1-10 Menit\n• Garansi: Full ✅", inline=True)
    e.set_footer(text="MIPI STORE • Fast & Aman • Klik Order di bawah!")
    if PRICELIST_BANNER_URL: e.set_image(url=PRICELIST_BANNER_URL)
    return e

def make_panel_pricelist_embed():
    return discord.Embed(title="⚙️ PANEL PRICELIST • MIPI STORE", description="Halo Raf! Mau ngapain?\n\n✏️ **Edit Harga** - Ganti harga barang\n➕ **Tambah Jualan** - Tambah barang baru\n📁 **Tambah Kategori** - Bikin kategori baru + emoji nitro\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)

def make_panel_emoji_embed():
    return discord.Embed(title="😍 PANEL EMOJI • MIPI STORE", description="Halo Raf! Mau ganti emoji yang mana?\n\n🎫 **Emoji Ticket**\n🏷️ **Emoji Pricelist**\n📌 **Emoji Vouch**\n⭐ **Emoji Reputation**\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)

# ===== DEBUG =====
@bot.command(name="ping")
async def ping_prefix(ctx):
    await ctx.send(f"Pong! Bot nyala ✅ | ID lu: `{ctx.author.id}` | Admin? {is_admin_ctx(ctx)}")
@bot.command(name="id")
async def id_prefix(ctx):
    await ctx.send(f"ID lu: `{ctx.author.id}`\nCopy ID ini, paste ke ADMIN_IDS di kode!")

# ===== VOUCH - ADA ! SAMA / =====
@bot.command(name="vouch")
async def vouch_prefix(ctx, user: discord.Member = None, produk: str = "Payout (20Kx)", rating: int = 5, *, ulasan: str = "Fast & Aman"):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    if user is None: return await ctx.send("Cara pake: `!vouch @buyer Payout (20Kx) 5 Fast banget`")
    if rating < 1: rating = 1
    if rating > 5: rating = 5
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

@app_commands.command(name="vouch", description="Buat Vouch Manual (Admin)")
@app_commands.describe(user="Tag pembeli", produk="Contoh: Payout (20Kx)", rating="Rating 1-5", ulasan="Ulasan buyer")
async def vouch_slash(i: discord.Interaction, user: discord.Member, produk: str = "Payout (20Kx)", rating: int = 5, ulasan: str = "Fast & Aman"):
    await i.response.defer(ephemeral=True)
    try:
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        if rating < 1: rating = 1
        if rating > 5: rating = 5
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
        await i.followup.send(f"❌ Error: {e}", ephemeral=True)
bot.tree.add_command(vouch_slash)

# ===== TICKET =====
class TicketFormModal(discord.ui.Modal, title="Formulir Pemesanan Tiket"):
    jenis = discord.ui.TextInput(label="Jenis Produk", placeholder="Contoh: Netflix 1 Bulan / Nitro Boost", required=True, max_length=100)
    jumlah = discord.ui.TextInput(label="Jumlah Produk", placeholder="1", default="1", required=True, max_length=10)
    catatan = discord.ui.TextInput(label="Catatan Tambahan", placeholder="Tuliskan catatan tambahan jika ada...", required=False, style=discord.TextStyle.paragraph, max_length=1000)
    async def on_submit(self, i: discord.Interaction):
        await create_ticket_new(i, self.jenis.value, self.jumlah.value, self.catatan.value)

class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="ticket_open_new")
    async def open_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        await i.response.send_modal(TicketFormModal())

class DoneModal(discord.ui.Modal, title="✅ Pesanan Selesai - Reputation"):
    produk = discord.ui.TextInput(label="Produk", placeholder="Contoh: Payout (20Kx)", required=True, max_length=100)
    nominal = discord.ui.TextInput(label="Nominal", placeholder="Contoh: 2300000", required=True, max_length=50)
    link_foto = discord.ui.TextInput(label="Link Foto Bukti", placeholder="Paste link foto bukti disini", required=True, max_length=500)
    async def on_submit(self, i: discord.Interaction):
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

async def send_reputation_and_close(channel, closer, attachments, link_foto=""):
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

async def close_ticket_logic(i: discord.Interaction, data: dict):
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

class TicketControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket", style=discord.ButtonStyle.secondary, emoji="🔒", custom_id="ticket_close_new")
    async def close_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        data = ticket_data.get(i.channel.id)
        if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
        await i.response.defer(ephemeral=True)
        await close_ticket_logic(i, data)
    @discord.ui.button(label="Klaim Tiket", style=discord.ButtonStyle.primary, emoji="🛡️", custom_id="ticket_claim_new")
    async def claim_ticket(self, i: discord.Interaction, b: discord.ui.Button):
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
    @discord.ui.button(label="Done", style=discord.ButtonStyle.success, emoji="✅", custom_id="ticket_done_new")
    async def done_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        data = ticket_data.get(i.channel.id)
        if not data: return await i.response.send_message("❌ Data ticket gak ketemu!", ephemeral=True)
        if not is_admin_slash(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
        await i.response.send_modal(DoneModal())

async def create_ticket_new(i, jenis, jumlah, catatan):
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

# ===== TICKET - ADA ! SAMA / =====
@bot.command(name="ticket", aliases=["tiket", "tickett"])
async def ticket_prefix(ctx):
    await ctx.send(embed=make_ticket_panel_embed(), view=TicketView())
    try: await ctx.message.delete()
    except: pass

@app_commands.command(name="ticket", description="Kirim Panel Ticket MIPI STORE")
async def ticket_slash(i: discord.Interaction):
    await i.response.defer(ephemeral=False)
    try:
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        await i.followup.send(embed=make_ticket_panel_embed(), view=TicketView())
    except Exception as e:
        await i.followup.send(f"❌ Error: {e}", ephemeral=True)
bot.tree.add_command(ticket_slash)

# ===== PRICELIST - ADA ! SAMA / - UDAH DI FIX 'title' + DEFER! =====
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d = load_pl()
        options = []
        for k, v in d.items():
            title = v.get("title", k.upper())
            items = v.get("items", "")
            first = items.split("\n")[0].replace("• ", "") if items else "Lihat harga"
            options.append(discord.SelectOption(label=title[:100], value=k, description=first[:100]))
        super().__init__(placeholder="🎫 Pilih Kategori Produk...", options=options, custom_id="pl_select_new")
    async def callback(self, i: discord.Interaction):
        d = load_pl()[self.values[0]]
        title = d.get("title", self.values[0].upper())
        emoji = d.get("emoji", "🏷️")
        items = d.get("items", "• Barang baru - Rp 0")
        e = discord.Embed(title=f"{emoji} {title} • MIPI\nSTORE", description=("━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" f"{items}\n\n" "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n" "🔹 *Order via Ticket ya!*\n" "🔹 *Fast & Aman, 100% Terpercaya!*"), color=DARK)
        e.set_footer(text="MIPI STORE • Fast & Aman")
        await i.response.send_message(embed=e, ephemeral=True)

class PricelistView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PricelistSelect())
    @discord.ui.button(label="Order Sekarang", style=discord.ButtonStyle.success, emoji="🎫", custom_id="pl_order_now")
    async def order_btn(self, i: discord.Interaction, b: discord.ui.Button):
        await i.response.send_message("🎫 Silakan buka ticket di channel ticket untuk order ya!", ephemeral=True)

@bot.command(name="pricelist", aliases=["priclist", "pricelistt", "pl"])
async def pricelist_prefix(ctx):
    try:
        await ctx.send(embed=make_pricelist_embed(), view=PricelistView())
    except Exception as e:
        await ctx.send(f"❌ Error pricelist: {e}")
    try: await ctx.message.delete()
    except: pass

@app_commands.command(name="pricelist", description="Lihat Pricelist MIPI STORE")
async def pricelist_slash(i: discord.Interaction):
    await i.response.defer(ephemeral=False)
    try:
        await i.followup.send(embed=make_pricelist_embed(), view=PricelistView())
    except Exception as e:
        await i.followup.send(f"❌ Error pricelist: {e}")
bot.tree.add_command(pricelist_slash)

# ===== PANEL PRICELIST - ADA ! SAMA / =====
class EditHargaModal(discord.ui.Modal, title="✏️ Edit Harga"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="send / vilog / payout / nitro / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Item", placeholder="Contoh: 100 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga Baru", placeholder="Contoh: Rp 14.000", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.kategori.value.lower()
        if k in d:
            lines = d[k].get("items", "").split("\n")
            new = [f"• {self.nama.value} - {self.harga.value}" if self.nama.value.lower() in l.lower() else l for l in lines]
            d[k]["items"] = "\n".join(new); save_pl(d)
            await i.response.send_message(f"✅ {self.nama.value} di {k} jadi {self.harga.value}!", ephemeral=True)
        else: await i.response.send_message("❌ Kategori gak ketemu!", ephemeral=True)
class TambahJualanModal(discord.ui.Modal, title="➕ Tambah Jualan"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="send / vilog / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Barang", placeholder="Contoh: 2000 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga", placeholder="Contoh: Rp 260.000", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.kategori.value.lower()
        if k in d:
            d[k]["items"] = d[k].get("items", "") + f"\n• {self.nama.value} - {self.harga.value}"; save_pl(d)
            await i.response.send_message(f"✅ Berhasil tambah {self.nama.value} - {self.harga.value} ke {k}!", ephemeral=True)
class TambahKategoriModal(discord.ui.Modal, title="📁 Tambah Kategori Baru"):
    nama = discord.ui.TextInput(label="Nama Kategori (huruf kecil, tanpa spasi)", placeholder="Contoh: akun", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro", placeholder="Paste <:mipi:123456789> disini", required=True)
    judul = discord.ui.TextInput(label="Judul Tampil", placeholder="Contoh: AKUN ROBLOX", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.nama.value.lower().replace(" ","_")
        d[k] = {"title": self.judul.value, "emoji": self.emoji.value, "items": "• Barang baru - Rp 0"}
        save_pl(d)
        await i.response.send_message(f"✅ Kategori baru {self.judul.value} {self.emoji.value} berhasil dibuat!", ephemeral=True)
class PanelPricelistView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Edit Harga", style=discord.ButtonStyle.primary, emoji="✏️", custom_id="pl_edit_harga_new")
    async def e1(self, i, b): await i.response.send_modal(EditHargaModal())
    @discord.ui.button(label="Tambah Jualan", style=discord.ButtonStyle.success, emoji="➕", custom_id="pl_tambah_new")
    async def e2(self, i, b): await i.response.send_modal(TambahJualanModal())
    @discord.ui.button(label="Tambah Kategori", style=discord.ButtonStyle.primary, emoji="📁", custom_id="pl_kategori_new")
    async def e4(self, i, b): await i.response.send_modal(TambahKategoriModal())

@bot.command(name="panel-pricelist", aliases=["panelharga", "harga"])
async def panel_pl_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    await ctx.send(embed=make_panel_pricelist_embed(), view=PanelPricelistView())
    try: await ctx.message.delete()
    except: pass
@app_commands.command(name="panel-pricelist", description="Panel Admin Pricelist - Ganti Harga!")
async def panel_pl_slash(i: discord.Interaction):
    await i.response.defer(ephemeral=True)
    try:
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only! ID lu belum masuk ADMIN_IDS! Ketik !id buat cek!", ephemeral=True)
        await i.followup.send(embed=make_panel_pricelist_embed(), view=PanelPricelistView(), ephemeral=True)
    except Exception as e:
        await i.followup.send(f"❌ Error: {e}", ephemeral=True)
bot.tree.add_command(panel_pl_slash)

# ===== PANEL EMOJI - ADA ! SAMA / =====
class GantiEmojiSistemModal(discord.ui.Modal, title="😍 Ganti Emoji Sistem"):
    def __init__(self, key: str, label: str):
        super().__init__()
        self.key = key
        self.emoji_input = discord.ui.TextInput(label=f"Emoji Baru Buat {label}", placeholder="Paste <:mipi:123456789> atau <a:mipi:123456789> disini", required=True)
        self.add_item(self.emoji_input)
    async def on_submit(self, i: discord.Interaction):
        d = load_emoji(); d[self.key] = self.emoji_input.value.strip(); save_emoji(d)
        await i.response.send_message(f"✅ Emoji {self.key} berhasil diganti jadi {self.emoji_input.value}!", ephemeral=True)
class GantiEmojiKategoriModal(discord.ui.Modal, title="😍 Ganti Emoji Kategori Pricelist"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="send / vilog / payout / nitro / boost / dll", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro Baru", placeholder="Paste <:mipi:123456789> disini", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.kategori.value.lower()
        if k in d:
            d[k]["emoji"] = self.emoji.value; save_pl(d)
            await i.response.send_message(f"✅ Emoji kategori {k} diganti jadi {self.emoji.value}!", ephemeral=True)
        else: await i.response.send_message("❌ Kategori gak ketemu!", ephemeral=True)
class PanelEmojiView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Emoji Ticket", style=discord.ButtonStyle.primary, emoji="🎫", custom_id="emoji_ticket")
    async def b1(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("ticket", "Ticket"))
    @discord.ui.button(label="Emoji Pricelist", style=discord.ButtonStyle.primary, emoji="🏷️", custom_id="emoji_pricelist")
    async def b2(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("pricelist", "Pricelist"))
    @discord.ui.button(label="Emoji Vouch", style=discord.ButtonStyle.primary, emoji="📌", custom_id="emoji_vouch")
    async def b3(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("vouch", "Vouch"))
    @discord.ui.button(label="Emoji Reputation", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="emoji_rep")
    async def b4(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("reputation", "Reputation"))
    @discord.ui.button(label="Emoji Bintang", style=discord.ButtonStyle.secondary, emoji="⭐", custom_id="emoji_star")
    async def b5(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("vouch_star", "Bintang Rating"))
    @discord.ui.button(label="Emoji Pembeli", style=discord.ButtonStyle.secondary, emoji="👤", custom_id="emoji_buyer")
    async def b6(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("buyer", "Pembeli"))
    @discord.ui.button(label="Emoji Produk", style=discord.ButtonStyle.secondary, emoji="➕", custom_id="emoji_produk")
    async def b7(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("produk", "Produk"))
    @discord.ui.button(label="Emoji Nominal", style=discord.ButtonStyle.secondary, emoji="🪙", custom_id="emoji_nominal")
    async def b8(self, i, b): await i.response.send_modal(GantiEmojiSistemModal("nominal", "Nominal"))
    @discord.ui.button(label="Emoji Kategori Pricelist", style=discord.ButtonStyle.success, emoji="😍", custom_id="emoji_kategori")
    async def b9(self, i, b): await i.response.send_modal(GantiEmojiKategoriModal())
    @discord.ui.button(label="Lihat Semua Emoji", style=discord.ButtonStyle.secondary, emoji="👀", custom_id="emoji_lihat")
    async def b10(self, i, b):
        d = load_emoji()
        txt = "\n".join([f"{v} = `{k}`" for k, v in d.items()])
        await i.response.send_message(embed=discord.Embed(title="👀 Semua Emoji Saat Ini • MIPI STORE", description=txt, color=PINK), ephemeral=True)

@bot.command(name="panel-emoji", aliases=["panelemoji", "emoji"])
async def panel_emoji_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    await ctx.send(embed=make_panel_emoji_embed(), view=PanelEmojiView())
    try: await ctx.message.delete()
    except: pass
@app_commands.command(name="panel-emoji", description="Panel Ganti Semua Emoji Jadi Nitro!")
async def panel_emoji_slash(i: discord.Interaction):
    await i.response.defer(ephemeral=True)
    try:
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!", ephemeral=True)
        await i.followup.send(embed=make_panel_emoji_embed(), view=PanelEmojiView(), ephemeral=True)
    except Exception as e:
        await i.followup.send(f"❌ Error: {e}", ephemeral=True)
bot.tree.add_command(panel_emoji_slash)

@bot.event
async def on_ready():
    bot.add_view(TicketView())
    bot.add_view(TicketControlView())
    bot.add_view(PanelPricelistView())
    bot.add_view(PanelEmojiView())
    bot.add_view(PricelistView())
    print(f"✅ Bot online sebagai {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Sync {len(synced)} slash commands! ! + / dua-duanya aktif!")
    except Exception as e:
        print(f"Sync error: {e}")

bot.run(TOKEN)
