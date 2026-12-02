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

# ===== SETTING MIPI STORE - SEMUA UDAH DI KUNCI! =====
ADMIN_IDS = [123456789012345678]  # GANTI SAMA ID DISCORD LU!
LOG_CHANNEL_ID = 1577221997166067754  # Ticket Log
VOUCH_CHANNEL_ID = 1561769924085686384  # Vouch
REPUTATION_CHANNEL_ID = 1577220129840955422  # Reputation
VOUCH_BANNER_URL = ""
TICKET_BANNER_URL = ""
REPUTATION_BANNER_URL = ""

def is_admin(i: discord.Interaction):
    return i.user.id in ADMIN_IDS or i.user.guild_permissions.administrator
def is_admin_ctx(ctx):
    return ctx.author.id in ADMIN_IDS or ctx.author.guild_permissions.administrator

PINK = 0xFF70A6
BLUE_BAR = 0x5865F2
GOLD = 0xFFD700
DARK = 0x2B2D31

PL_FILE = "pricelist.json"
TICKET_FILE = "ticket_counter.json"
VOUCH_FILE = "vouch_counter.json"
REPUTATION_FILE = "reputation_counter.json"
EMOJI_FILE = "emoji_config.json"

EMOJI_DEFAULT = {
    "ticket": "🎫",
    "ticket_open": "🎫",
    "close": "🔒",
    "claim": "🛡️",
    "done": "✅",
    "pricelist": "🏷️",
    "vouch": "📌",
    "vouch_star": "⭐",
    "reputation": "⭐",
    "reputation_done": "✅",
    "buyer": "👤",
    "produk": "➕",
    "nominal": "🪙",
    "tanggal": "📅",
    "status": "✅",
    "testi": "🎫",
    "thanks": "🌟",
    "edit_harga": "✏️",
    "tambah": "➕",
    "kategori": "📁",
    "panel": "⚙️"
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

PRICELIST_DEFAULT = {
    "send": {"title": "ROBUX SEND", "emoji": "💸", "items": "• 100 Robux - Rp 15.000\n• 500 Robux - Rp 70.000\n• 1000 Robux - Rp 135.000"},
    "vilog": {"title": "ROBUX VILOG", "emoji": "🎥", "items": "• 100 Robux - Rp 13.000\n• 500 Robux - Rp 62.000\n• 1000 Robux - Rp 120.000"},
    "payout": {"title": "ROBUX PAYOUT", "emoji": "💰", "items": "• 100 Robux - Rp 11.000\n• 500 Robux - Rp 55.000\n• 1000 Robux - Rp 110.000"},
    "plus": {"title": "ROBLOX PLUS", "emoji": "➕", "items": "• Plus 1 Bulan - Rp 75.000\n• Plus 3 Bulan - Rp 210.000"},
    "nitro": {"title": "NITRO", "emoji": "💎", "items": "• Nitro Basic 1 Bulan - Rp 45.000\n• Nitro Full 1 Bulan - Rp 95.000"},
    "boost": {"title": "BOOST", "emoji": "🚀", "items": "• 1 Boost 1 Bulan - Rp 18.000\n• 14 Boost 1 Bulan - Rp 220.000"},
    "offsale": {"title": "ITEM OFFSALE", "emoji": "🛒", "items": "• Cek harga via Ticket!\n• Rate menyesuaikan harga item"},
    "limited": {"title": "ITEM LIMITED", "emoji": "👑", "items": "• Cek harga via Ticket!\n• Rate menyesuaikan RAP"},
}
def load_pl():
    try: return json.load(open(PL_FILE))
    except:
        json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"), indent=2)
        return PRICELIST_DEFAULT
def save_pl(d): json.dump(d, open(PL_FILE,"w"), indent=2)
if not os.path.exists(PL_FILE):
    json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"))
if not os.path.exists(EMOJI_FILE):
    json.dump(EMOJI_DEFAULT, open(EMOJI_FILE,"w"))
def load_counter():
    try: return json.load(open(TICKET_FILE))["count"]
    except: return 0
def save_counter(n): json.dump({"count": n}, open(TICKET_FILE,"w"))
def get_next_ticket_number():
    n = load_counter() + 1
    save_counter(n)
    return n
def load_vouch_counter():
    try: return json.load(open(VOUCH_FILE))["count"]
    except: return 0
def save_vouch_counter(n): json.dump({"count": n}, open(VOUCH_FILE,"w"))
def get_next_vouch_number():
    n = load_vouch_counter() + 1
    save_vouch_counter(n)
    return n
def load_rep_counter():
    try: return json.load(open(REPUTATION_FILE))["count"]
    except: return 0
def save_rep_counter(n): json.dump({"count": n}, open(REPUTATION_FILE,"w"))
def get_next_rep_number():
    n = load_rep_counter() + 1
    save_rep_counter(n)
    return n

ticket_data = {}

def make_vouch_embed(vouch_num, buyer_mention, produk_full, rating, ulasan, seller_name, ticket_id_str):
    stars = E("vouch_star") * rating
    e = discord.Embed(title=f"{E('vouch')} Vouch #{vouch_num}", description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('buyer')} **Pelanggan:** {buyer_mention}\n{E('produk')} **Layanan Produk:** `{produk_full}`\n{E('vouch_star')} **Rating:** {stars} `( {rating} / 5 )`\n{E('thanks')} **Ulasan:** `{ulasan}`\n{E('claim')} **Seller / Staff:** `{seller_name}`\n{E('testi')} **ID Tiket:** `{ticket_id_str}`\n\n━━━━━━━━━━━━━━━━━━━━━━", color=PINK)
    if VOUCH_BANNER_URL: e.set_image(url=VOUCH_BANNER_URL)
    e.set_footer(text="MIPI STORE")
    return e

def make_reputation_embed(rep_num, buyer_mention, produk, nominal, tanggal_str):
    e = discord.Embed(
        title=f"{E('reputation')} PESANAN SELESAI",
        description=(
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"{E('testi')} **No Testi:** `#{rep_num}`\n"
            f"{E('buyer')} **Pembeli:** {buyer_mention}\n"
            f"{E('produk')} **Produk:** `{produk}`\n"
            f"{E('nominal')} **Nominal:** `{nominal}`\n"
            f"{E('tanggal')} **Tanggal:** `{tanggal_str}`\n"
            f"{E('status')} **Status:** `Done`\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"{E('thanks')} *Terima kasih sudah membeli dan mempercayai toko kami!*"
        ),
        color=PINK
    )
    if REPUTATION_BANNER_URL: e.set_image(url=REPUTATION_BANNER_URL)
    e.set_footer(text="MIPI STORE")
    return e

def make_ticket_panel_embed():
    return discord.Embed(
        title=f"{E('ticket')} PUSAT TIKET • MIPI\nSTORE",
        description=(
            "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan\n"
            "transaksi resmi **MIPI STORE**.\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*"
        ),
        color=DARK
    )

# ===== VOUCH =====
class VouchUlasanModal(discord.ui.Modal, title="⭐ Masukkan Ulasan"):
    def __init__(self, rating: int, produk_full: str, seller_name: str, ticket_id_str: str):
        super().__init__()
        self.rating = rating; self.produk_full = produk_full; self.seller_name = seller_name; self.ticket_id_str = ticket_id_str
        self.ulasan = discord.ui.TextInput(label="Ulasan", placeholder="Contoh: Fast banget, amanah!", required=True, style=discord.TextStyle.paragraph, max_length=1000)
        self.add_item(self.ulasan)
    async def on_submit(self, i: discord.Interaction):
        await i.response.defer(ephemeral=True)
        num = get_next_vouch_number()
        e = make_vouch_embed(num, i.user.mention, self.produk_full, self.rating, self.ulasan.value, self.seller_name, self.ticket_id_str)
        vouch_ch = bot.get_channel(VOUCH_CHANNEL_ID)
        if vouch_ch is None:
            try: vouch_ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
            except: vouch_ch = None
        if vouch_ch:
            await vouch_ch.send(embed=e)
            await i.followup.send(f"✅ Makasih vouch nya! Udah ke kirim ke {vouch_ch.mention} 💗", ephemeral=True)

class VouchStarsView(discord.ui.View):
    def __init__(self, produk_full: str, seller_name: str, ticket_id_str: str):
        super().__init__(timeout=None)
        self.produk_full = produk_full; self.seller_name = seller_name; self.ticket_id_str = ticket_id_str
    @discord.ui.button(label="1", emoji="⭐", style=discord.ButtonStyle.secondary, custom_id="vouch_star_1")
    async def s1(self, i, b): await i.response.send_modal(VouchUlasanModal(1, self.produk_full, self.seller_name, self.ticket_id_str))
    @discord.ui.button(label="2", emoji="⭐", style=discord.ButtonStyle.secondary, custom_id="vouch_star_2")
    async def s2(self, i, b): await i.response.send_modal(VouchUlasanModal(2, self.produk_full, self.seller_name, self.ticket_id_str))
    @discord.ui.button(label="3", emoji="⭐", style=discord.ButtonStyle.secondary, custom_id="vouch_star_3")
    async def s3(self, i, b): await i.response.send_modal(VouchUlasanModal(3, self.produk_full, self.seller_name, self.ticket_id_str))
    @discord.ui.button(label="4", emoji="⭐", style=discord.ButtonStyle.secondary, custom_id="vouch_star_4")
    async def s4(self, i, b): await i.response.send_modal(VouchUlasanModal(4, self.produk_full, self.seller_name, self.ticket_id_str))
    @discord.ui.button(label="5", emoji="⭐", style=discord.ButtonStyle.primary, custom_id="vouch_star_5")
    async def s5(self, i, b): await i.response.send_modal(VouchUlasanModal(5, self.produk_full, self.seller_name, self.ticket_id_str))

@bot.tree.command(name="vouch", description="Buat Vouch Manual (Admin)")
@app_commands.describe(user="Tag pembeli", produk="Contoh: Payout (20Kx)", rating="Rating 1-5", ulasan="Ulasan buyer", seller="Nama seller/staff", ticket_id="ID Tiket, contoh: MIPI-182")
async def vouch_cmd(i: discord.Interaction, user: discord.Member, produk: str, rating: int = 5, ulasan: str = "Fast & Aman", seller: str = "MIPI STORE", ticket_id: str = "MIPI-1"):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    if rating < 1: rating = 1
    if rating > 5: rating = 5
    num = get_next_vouch_number()
    if not ticket_id.startswith("#"): ticket_id = f"#{ticket_id}"
    e = make_vouch_embed(num, user.mention, produk, rating, ulasan, seller, ticket_id)
    vouch_ch = bot.get_channel(VOUCH_CHANNEL_ID)
    if vouch_ch is None:
        try: vouch_ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
        except: vouch_ch = None
    if vouch_ch:
        await vouch_ch.send(embed=e)
        await i.response.send_message(f"✅ Vouch untuk {user.mention} berhasil di kirim ke {vouch_ch.mention}!", ephemeral=True)
    else:
        await i.response.send_message(embed=e)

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
        except:
            nominal_str = self.nominal.value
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
    buyer_mention = f"<@{data['user']}>"
    e = make_reputation_embed(rep_num, buyer_mention, data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"), tanggal_str)
    if link_foto: e.set_image(url=link_foto)
    rep_ch = bot.get_channel(REPUTATION_CHANNEL_ID)
    if rep_ch is None and REPUTATION_CHANNEL_ID != 0:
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
        if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
        if data.get("claimed_by"):
            return await i.response.send_message(f"❌ Udah di klaim sama <@{data['claimed_by']}>!", ephemeral=True)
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
        if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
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

# ===== PANEL TICKET - SLASH + PREFIX ! =====
@bot.tree.command(name="ticket", description="Kirim Panel Ticket MIPI STORE")
async def ticket_cmd(i: discord.Interaction):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    await i.response.send_message(embed=make_ticket_panel_embed(), view=TicketView())

@bot.command(name="ticket")
async def ticket_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    try: await ctx.message.delete()
    except: pass
    await ctx.send(embed=make_ticket_panel_embed(), view=TicketView())

# ===== PRICELIST =====
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d = load_pl()
        options = [discord.SelectOption(label=v["title"][:100], value=k, description=v["title"][:100]) for k, v in d.items()]
        super().__init__(placeholder="Pilih Kategori Produk", options=options, custom_id="pl_select_new")
    async def callback(self, i: discord.Interaction):
        d = load_pl()[self.values[0]]
        e = discord.Embed(title=f"{d.get('emoji','')} {d['title']} • MIPI STORE", description=f"{d['items']}\n\n💗 Order via Ticket ya!", color=PINK)
        e.set_footer(text="MIPI STORE • Fast & Aman")
        await i.response.send_message(embed=e, ephemeral=True)
class PricelistView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PricelistSelect())

def make_pricelist_embed():
    d = load_pl()
    list_txt = "\n".join([f"• {v.get('emoji','')} {v['title']}" for v in d.values()])
    return discord.Embed(title=f"{E('pricelist')} DAFTAR HARGA\nROBUX • MIPI STORE", description=f"🎫 Silakan pilih kategori produk pada menu dropdown di bawah:\n{list_txt}\n\n• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.\n• Rincian harga akan muncul secara privat (mode dismiss message).", color=PINK)

@bot.tree.command(name="pricelist", description="Lihat Pricelist MIPI STORE")
async def pricelist_cmd(i: discord.Interaction):
    await i.response.send_message(embed=make_pricelist_embed(), view=PricelistView())
@bot.command(name="pricelist")
async def pricelist_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    try: await ctx.message.delete()
    except: pass
    await ctx.send(embed=make_pricelist_embed(), view=PricelistView())

# ===== PANEL PRICELIST - GANTI HARGA =====
class EditHargaModal(discord.ui.Modal, title="✏️ Edit Harga"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="send / vilog / payout / nitro / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Item", placeholder="Contoh: 100 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga Baru", placeholder="Contoh: Rp 14.000", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.kategori.value.lower()
        if k in d:
            lines = d[k]["items"].split("\n")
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
            d[k]["items"] += f"\n• {self.nama.value} - {self.harga.value}"; save_pl(d)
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

def make_panel_pricelist_embed():
    return discord.Embed(title="⚙️ PANEL PRICELIST • MIPI STORE", description="Halo Raf! Mau ngapain?\n\n✏️ **Edit Harga** - Ganti harga barang\n➕ **Tambah Jualan** - Tambah barang baru\n📁 **Tambah Kategori** - Bikin kategori baru + emoji nitro\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)

@bot.tree.command(name="panel-pricelist", description="Panel Admin Pricelist - Ganti Harga!")
async def panel_pl_cmd(i: discord.Interaction):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    await i.response.send_message(embed=make_panel_pricelist_embed(), view=PanelPricelistView(), ephemeral=True)
@bot.command(name="panel-pricelist")
async def panel_pl_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    try: await ctx.message.delete()
    except: pass
    await ctx.send(embed=make_panel_pricelist_embed(), view=PanelPricelistView())

# ===== PANEL EMOJI - SEMUA BISA JADI NITRO! =====
class GantiEmojiSistemModal(discord.ui.Modal, title="😍 Ganti Emoji Sistem"):
    def __init__(self, key: str, label: str):
        super().__init__()
        self.key = key
        self.emoji_input = discord.ui.TextInput(label=f"Emoji Baru Buat {label}", placeholder="Paste <:mipi:123456789> atau <a:mipi:123456789> disini", required=True)
        self.add_item(self.emoji_input)
    async def on_submit(self, i: discord.Interaction):
        d = load_emoji()
        d[self.key] = self.emoji_input.value.strip()
        save_emoji(d)
        await i.response.send_message(f"✅ Emoji {self.key} berhasil diganti jadi {self.emoji_input.value}!\nCoba kirim ulang panel `!ticket` / `!pricelist` biar keliatan!", ephemeral=True)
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
        e = discord.Embed(title="👀 Semua Emoji Saat Ini • MIPI STORE", description=txt, color=PINK)
        await i.response.send_message(embed=e, ephemeral=True)

def make_panel_emoji_embed():
    return discord.Embed(
        title="😍 PANEL EMOJI • MIPI STORE",
        description=(
            "Halo Raf! Mau ganti emoji yang mana?\n\n"
            "🎫 **Emoji Ticket** - Emoji di judul ticket\n"
            "🏷️ **Emoji Pricelist** - Emoji di judul pricelist\n"
            "📌 **Emoji Vouch** - Emoji di judul vouch\n"
            "⭐ **Emoji Reputation** - Emoji di judul PESANAN SELESAI\n"
            "⭐ **Emoji Bintang** - Bintang rating vouch\n"
            "👤 **Emoji Pembeli** - Emoji Pembeli di reputation/vouch\n"
            "➕ **Emoji Produk** - Emoji Produk\n"
            "🪙 **Emoji Nominal** - Emoji Nominal\n"
            "😍 **Emoji Kategori Pricelist** - Emoji per kategori (send/vilog/nitro/dll)\n\n"
            "Cara dapetin emoji nitro:\n"
            "1. Ketik `\\:nama_emoji:` di Discord\n"
            "2. Copy yang muncul `<:mipi:123456789>`\n"
            "3. Paste di sini! Bisa juga yang gerak `<a:mipi:123456789>`\n\n"
            "Tinggal klik tombol di bawah ya! 👇"
        ),
        color=0xff69b4
    )

@bot.tree.command(name="panel-emoji", description="Panel Ganti Semua Emoji Jadi Nitro!")
async def panel_emoji_cmd(i: discord.Interaction):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    await i.response.send_message(embed=make_panel_emoji_embed(), view=PanelEmojiView(), ephemeral=True)
@bot.command(name="panel-emoji")
async def panel_emoji_prefix(ctx):
    if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!", delete_after=5)
    try: await ctx.message.delete()
    except: pass
    await ctx.send(embed=make_panel_emoji_embed(), view=PanelEmojiView())

@bot.tree.command(name="ganti-emoji", description="Ganti Emoji Sistem Cepat")
@app_commands.describe(bagian="ticket / pricelist / vouch / reputation / buyer / produk / nominal / bintang", emoji="Paste <:mipi:123456789> disini")
async def ganti_emoji_cmd(i: discord.Interaction, bagian: str, emoji: str):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    mapping = {"ticket": "ticket", "pricelist": "pricelist", "vouch": "vouch", "reputation": "reputation", "buyer": "buyer", "produk": "produk", "nominal": "nominal", "bintang": "vouch_star", "star": "vouch_star"}
    key = mapping.get(bagian.lower(), bagian.lower())
    d = load_emoji(); d[key] = emoji; save_emoji(d)
    await i.response.send_message(f"✅ Emoji {key} diganti jadi {emoji}!", ephemeral=True)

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
        print(f"✅ Sync {len(synced)} commands!")
    except Exception as e:
        print(f"Sync error: {e}")

bot.run(TOKEN)
