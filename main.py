import discord
from discord.ext import commands
from discord import app_commands
import asyncio
import json
import os
from datetime import datetime
import random

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

ADMIN_IDS = [123456789012345678]
def is_admin(i: discord.Interaction):
    return i.user.id in ADMIN_IDS or i.user.guild_permissions.administrator

PL_FILE = "pricelist.json"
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
    try:
        return json.load(open(PL_FILE))
    except:
        json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"), indent=2)
        return PRICELIST_DEFAULT
def save_pl(d): json.dump(d, open(PL_FILE,"w"), indent=2)
if not os.path.exists(PL_FILE):
    json.dump(PRICELIST_DEFAULT, open(PL_FILE,"w"))

ticket_data = {}
ticket_counter = [0]
def get_next_ticket_number():
    ticket_counter[0] += 1
    return ticket_counter[0]

class TicketFormModal(discord.ui.Modal, title="Formulir Pemesanan Tiket"):
    jenis = discord.ui.TextInput(label="Jenis Produk", placeholder="Contoh: Nitro Boost / Robux Send", required=True, max_length=100)
    jumlah = discord.ui.TextInput(label="Jumlah Produk", placeholder="1", default="1", required=True, max_length=10)
    catatan = discord.ui.TextInput(label="Catatan Tambahan", placeholder="Tuliskan catatan tambahan jika ada...", required=False, style=discord.TextStyle.paragraph, max_length=1000)
    async def on_submit(self, i: discord.Interaction):
        await create_ticket_new(i, self.jenis.value, self.jumlah.value, self.catatan.value)

class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.primary, emoji="🎫", custom_id="ticket_open_new")
    async def open_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        await i.response.send_modal(TicketFormModal())

class TicketControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket", style=discord.ButtonStyle.danger, emoji="🔒", custom_id="ticket_close_new")
    async def close_ticket(self, i: discord.Interaction, b: discord.ui.Button):
        data = ticket_data.get(i.channel.id)
        await i.response.defer()
        if data:
            dur = datetime.now() - data["created"]
            jam = int(dur.total_seconds() // 3600); menit = int((dur.total_seconds() % 3600)//60)
            log_ch = discord.utils.get(i.guild.channels, name="ticket-log")
            if log_ch:
                e = discord.Embed(title=f"🎫 LOG TIKET • MIPI STORE", color=0x2b2d31)
                e.add_field(name="🔹 Informasi Tiket", value=f"Pelanggan: <@{data['user']}>\nDitutup Oleh: {i.user.mention}\nWaktu Dibuat: {data['created'].strftime('%d/%m/%Y %H:%M')}\nWaktu Ditutup: {datetime.now().strftime('%d/%m/%Y %H:%M')}\nDurasi Layanan: {jam} Jam {menit} Menit", inline=False)
                e.add_field(name="➕ Detail Pesanan", value=f"Produk: {data['jenis']}\nJumlah: {data['jumlah']}\nCatatan: {data['catatan'] or '-'}\nTotal Transaksi: Rp {data.get('total',0):,}".replace(",", "."), inline=False)
                await log_ch.send(embed=e)
        await i.channel.send("🔒 Tiket ditutup, menghapus channel dalam 5 detik...")
        await asyncio.sleep(5)
        try: await i.channel.delete()
        except: pass

async def create_ticket_new(i, jenis, jumlah, catatan):
    await i.response.defer(ephemeral=True)
    g = i.guild
    cat = discord.utils.get(g.categories, name="TICKET")
    if not cat: cat = await g.create_category("TICKET")
    num = get_next_ticket_number()
    ch = await g.create_text_channel(f"ticket-{num}", category=cat)
    await ch.set_permissions(g.default_role, view_channel=False)
    await ch.set_permissions(i.user, view_channel=True, send_messages=True, read_message_history=True)
    ticket_data[ch.id] = {"num": num, "user": i.user.id, "jenis": jenis, "jumlah": jumlah, "catatan": catatan, "created": datetime.now(), "total": 0}
    e = discord.Embed(title=f"🎫 TIKET • MIPI STORE", description=f"👋 Halo {i.user.mention}!\n\n**Jenis Produk:** {jenis}\n**Jumlah:** {jumlah}\n**Catatan:** {catatan if catatan else '-'}\n\nAdmin akan segera melayani kamu! 💗", color=0x2b2d31)
    await ch.send(content=f"{i.user.mention}", embed=e, view=TicketControlView())
    await i.followup.send(f"✅ Tiket kamu dibuat! {ch.mention}", ephemeral=True)

@bot.tree.command(name="ticket", description="Kirim Panel Ticket MIPI STORE")
async def ticket_cmd(i: discord.Interaction):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    e = discord.Embed(title="🎫 PUSAT TIKET • MIPI STORE", description="Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan transaksi resmi **MIPI STORE**.\n\n💎 Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.\n\n📝 Isi formulir: Jenis Produk, Jumlah, Catatan.\n⏰ Admin akan membalas secepatnya!", color=0x2b2d31)
    await i.response.send_message(embed=e, view=TicketView())

class PricelistSelect(discord.ui.Select):
    def __init__(self):
        try:
            d = load_pl()
        except:
            d = PRICELIST_DEFAULT
        options = []
        for k, v in d.items():
            options.append(discord.SelectOption(label=v["title"][:100], value=k, description=v["title"][:100]))
        super().__init__(placeholder="Pilih Kategori Produk", options=options, custom_id="pl_select_new")
    async def callback(self, i: discord.Interaction):
        try:
            d = load_pl()[self.values[0]]
        except:
            d = PRICELIST_DEFAULT[self.values[0]]
        e = discord.Embed(title=f"{d.get('emoji','')} {d['title']} • MIPI STORE", description=f"{d['items']}\n\n💗 Order via Ticket ya!", color=0x2b2d31)
        e.set_footer(text="MIPI STORE • Fast & Aman")
        await i.response.send_message(embed=e, ephemeral=True)

class PricelistView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PricelistSelect())

@bot.tree.command(name="pricelist", description="Lihat Pricelist MIPI STORE")
async def pricelist_cmd(i: discord.Interaction):
    try:
        d = load_pl()
    except:
        d = PRICELIST_DEFAULT
        save_pl(d)
    list_txt = "\n".join([f"• {v.get('emoji','')} {v['title']}" for v in d.values()])
    e = discord.Embed(title="🏷️ DAFTAR HARGA\nROBUX • MIPI STORE", description=f"🎫 Silakan pilih kategori produk pada menu dropdown di bawah:\n{list_txt}\n\n• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.\n• Rincian harga akan muncul secara privat (mode dismiss message).", color=0x2b2d31)
    await i.response.send_message(embed=e, view=PricelistView())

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

class GantiEmojiModal(discord.ui.Modal, title="😍 Ganti Emoji Nitro"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="send / vilog / nitro / dll", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro Baru", placeholder="Paste <:mipi:123456789> di sini", required=True)
    async def on_submit(self, i):
        d = load_pl(); k = self.kategori.value.lower()
        if k in d:
            d[k]["emoji"] = self.emoji.value; save_pl(d)
            await i.response.send_message(f"✅ Emoji {k} diganti jadi {self.emoji.value}!", ephemeral=True)

class TambahKategoriModal(discord.ui.Modal, title="📁 Tambah Kategori Baru"):
    nama = discord.ui.TextInput(label="Nama Kategori (huruf kecil, tanpa spasi)", placeholder="Contoh: akun", required=True)
    emoji = discord.ui.TextInput(label="Emoji", placeholder="Contoh: <:akun:123456789> atau 🎮", required=True)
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
    @discord.ui.button(label="Ganti Emoji", style=discord.ButtonStyle.secondary, emoji="😍", custom_id="pl_emoji_new")
    async def e3(self, i, b): await i.response.send_modal(GantiEmojiModal())
    @discord.ui.button(label="Tambah Kategori", style=discord.ButtonStyle.primary, emoji="📁", custom_id="pl_kategori_new")
    async def e4(self, i, b): await i.response.send_modal(TambahKategoriModal())

@bot.tree.command(name="panel-pricelist", description="Panel Admin Pricelist - Tinggal Klik!")
async def panel_pl_cmd(i: discord.Interaction):
    if not is_admin(i): return await i.response.send_message("❌ Admin only!", ephemeral=True)
    e = discord.Embed(title="⚙️ PANEL PRICELIST • MIPI STORE", description="Halo Raf! Mau ngapain?\n\n✏️ **Edit Harga** - Ganti harga barang\n➕ **Tambah Jualan** - Tambah barang baru\n😍 **Ganti Emoji** - Ganti emoji pake emoji nitro lu\n📁 **Tambah Kategori** - Bikin kategori baru\n\n**Cara ambil Emoji Nitro:**\nKetik `\\:nama_emoji:` di Discord\nNanti muncul `<:nama:123...>` - copy paste ke formulir!\n\nTinggal klik tombol di bawah ya! 👇", color=0xff69b4)
    await i.response.send_message(embed=e, view=PanelPricelistView(), ephemeral=True)

@bot.event
async def on_ready():
    print(f"✅ Bot online sebagai {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Sync {len(synced)} commands!")
    except Exception as e:
        print(f"Sync error: {e}")

bot.run(TOKEN)
