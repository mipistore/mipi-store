import discord
from discord.ext import commands
import asyncio, json, os, traceback, random
from datetime import datetime, timedelta
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp
TOKEN = os.getenv("DISCORD_TOKEN")
VOICE_CHANNEL_ID = int(os.getenv("VOICE_CHANNEL_ID", "0"))
SPOTIFY_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
sp = None
if SPOTIFY_ID and SPOTIFY_SECRET:
    try: sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=SPOTIFY_ID, client_secret=SPOTIFY_SECRET))
    except: pass
ydl_opts = {'format': 'bestaudio/best', 'quiet': True, 'noplaylist': True, 'default_search': 'ytsearch', 'extract_flat': False, 'no_warnings': True}
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.dm_messages = True
intents.voice_states = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)
ADMIN_IDS = [123456789012345678]
LOG_CHANNEL_ID = 1577221997166067754
VOUCH_CHANNEL_ID = 1577220207313682434
REPUTATION_CHANNEL_ID = 1577220129840955422
WELCOME_CHANNEL_ID = 1577133772325781554
TICKET_CATEGORY_ID = 1577220968865079338
STATUS_SHOP_CHANNEL_ID = 1577218560084934740
OPERATIONAL_CHANNEL_ID = 1577218742008418365
BANNER_MIPI = "https://raw.githubusercontent.com/mipistore/mipi-music-bot/main/IMG_7920.jpeg"
def is_admin_ctx(ctx):
    user = getattr(ctx, "author", None) or getattr(ctx, "user", None)
    if user is None: return False
    if user.id in ADMIN_IDS: return True
    perms = getattr(user, "guild_permissions", None) or getattr(ctx, "permissions", None)
    if perms and getattr(perms, "administrator", False): return True
    return False
PINK = 0xFF70A6
BLUE = 0x5865F2
DARK = 0x2B2D31
GREEN = 0x57F287
GOLD = 0xFEE75C
RED = 0xED4245
PURPLE = 0x9B59B6
PL_FILE = "pricelist.json"
TICKET_FILE = "ticket_counter.json"
VOUCH_FILE = "vouch_counter.json"
REP_FILE = "reputation_counter.json"
EMOJI_FILE = "emoji_config.json"
CFG_FILE = "config.json"
PAY_FILE = "pay_config.json"
STOCK_FILE = "stock.json"
PROMO_FILE = "promo.json"
LEVEL_FILE = "level.json"
AFK_FILE = "afk.json"
ORDER_FILE = "orders.json"
BLACKLIST_FILE = "blacklist.json"
WARN_FILE = "warn.json"
GIVE_FILE = "giveaway.json"
def log_error(t, e):
    print(f"ERROR {t} {e}"); traceback.print_exc()
def now_str(): return datetime.now().strftime("%m/%d/%y %H:%M")
def today(): return datetime.now().strftime("%Y-%m-%d")
def jload(f, default):
    try: return json.load(open(f))
    except: return default
def jsave(f, d):
    try: json.dump(d, open(f, "w"), indent=2)
    except Exception as e: log_error("JSAVE", e)
async def safe_delete(m):
    try: await m.delete()
    except: pass
CFG_DEFAULT = {"banner": BANNER_MIPI, "welcome_on": True, "dm_promo_on": True, "dm_review_on": True, "welcome_text": "Selamat Datang di MIPI STORE!", "promo_text": "Halo! Lagi cari Robux murah dan aman? MIPI STORE tempatnya!", "ticket_category": "TICKET", "shop_name": "MIPI STORE", "maintenance": False, "join_reward": 50, "daily_reward": 100, "shop_status": "open", "open_time": "08:00", "close_time": "23:00", "status_reason": ""}
def load_cfg():
    try:
        d = json.load(open(CFG_FILE))
        for k, v in CFG_DEFAULT.items():
            if k not in d: d[k] = v
        return d
    except:
        json.dump(CFG_DEFAULT, open(CFG_FILE, "w"), indent=2); return CFG_DEFAULT
def save_cfg(d):
    try: json.dump(d, open(CFG_FILE, "w"), indent=2)
    except Exception as e: log_error("SAVE_CFG", e)
def CFG(k): return load_cfg().get(k, CFG_DEFAULT.get(k))
PAY_DEFAULT = {"qris_url": BANNER_MIPI, "qris_name": "MIPI STORE", "dana": "0812-XXXX-XXXX", "dana_name": "Rafii", "ovo": "0812-XXXX-XXXX", "ovo_name": "Rafii", "gopay": "0812-XXXX-XXXX", "gopay_name": "Rafii", "bank": "BCA - 1234567890 a.n Rafii", "bank2": "DANA - 0812XXXXXXX a.n Rafii", "pulsa": "0812-XXXX-XXXX (Telkomsel)", "shopeepay": "0812-XXXX-XXXX", "note": "Kirim bukti TF ke tiket! Jangan TF sebelum admin konfirmasi!"}
def load_pay():
    try:
        d = json.load(open(PAY_FILE))
        for k, v in PAY_DEFAULT.items():
            if k not in d: d[k] = v
        return d
    except:
        json.dump(PAY_DEFAULT, open(PAY_FILE, "w"), indent=2); return PAY_DEFAULT
def save_pay(d):
    try: json.dump(d, open(PAY_FILE, "w"), indent=2)
    except Exception as e: log_error("SAVE_PAY", e)
def PAY(k): return load_pay().get(k, PAY_DEFAULT.get(k, "-"))
EMOJI_DEFAULT = {"ticket": "🎫", "close": "🔒", "claim": "🛡️", "done": "✅", "pricelist": "🏷️", "vouch": "📌", "vouch_star": "⭐", "reputation": "⭐", "buyer": "👤", "produk": "➕", "nominal": "🪙", "tanggal": "📅", "status": "✅", "testi": "🎫", "thanks": "🌟"}
def load_emoji():
    try:
        d = json.load(open(EMOJI_FILE))
        for k, v in EMOJI_DEFAULT.items():
            if k not in d: d[k] = v
        return d
    except:
        json.dump(EMOJI_DEFAULT, open(EMOJI_FILE, "w"), indent=2); return EMOJI_DEFAULT
def save_emoji(d):
    try: json.dump(d, open(EMOJI_FILE, "w"), indent=2)
    except: pass
def E(k):
    try: return load_emoji().get(k, EMOJI_DEFAULT.get(k, "✨"))
    except: return "✨"
STOCK_DEFAULT = {"vilog": 10000, "send": 10000, "payout": 5000, "nitro": 5, "offsale": 20, "limited": 10, "serverboost": 100, "robloxplus": 50, "jasabot": 999, "jasasetup": 999, "perbaikidc": 999}
def load_stock(): return jload(STOCK_FILE, STOCK_DEFAULT)
def save_stock(d): jsave(STOCK_FILE, d)
def add_stock(k, n):
    d = load_stock(); d[k] = d.get(k, 0) + n; save_stock(d); return d[k]
PROMO_DEFAULT = [{"code": "MIPI10", "disc": 10, "desc": "Diskon 10 persen All Item", "active": True}, {"code": "WELCOME20", "disc": 20, "desc": "Diskon 20 persen Buat Member Baru", "active": True}, {"code": "GACOR15", "disc": 15, "desc": "Diskon 15 persen Gacor", "active": True}]
def load_promo(): return jload(PROMO_FILE, PROMO_DEFAULT)
def save_promo(d): jsave(PROMO_FILE, d)
def check_promo(code):
    for p in load_promo():
        if p["code"].lower() == code.lower() and p.get("active", True): return p
    return None
PRICELIST_DEFAULT = {"vilog": {"title": "Robux Vilog", "emoji": "📁", "items": "100 Robux - Rp 18.500\n200 Robux - Rp 35.000\n300 Robux - Rp 51.000\n400 Robux - Rp 68.000\n500 Robux - Rp 80.000\n600 Robux - Rp 97.000\n700 Robux - Rp 114.000\n800 Robux - Rp 132.000\n900 Robux - Rp 151.000\n1000 Robux - Rp 160.000\n1500 Robux - Rp 245.000\n2000 Robux - Rp 310.000\n5000 Robux - Rp 775.000\n10000 Robux - Rp 1.500.000"}, "send": {"title": "Robux Send", "emoji": "📁", "items": "100 Robux - Rp 15.500\n200 Robux - Rp 31.000\n300 Robux - Rp 46.500\n400 Robux - Rp 62.000\n500 Robux - Rp 73.000\n600 Robux - Rp 88.000\n700 Robux - Rp 108.000\n800 Robux - Rp 118.000\n900 Robux - Rp 133.000\n1000 Robux - Rp 145.000\n1500 Robux - Rp 218.000\n2000 Robux - Rp 290.000\n5000 Robux - Rp 725.000\n10000 Robux - Rp 1.450.000"}, "payout": {"title": "Robux Payout", "emoji": "📁", "items": "500 Robux - Rp 67.500\n1000 Robux - Rp 135.000\n1500 Robux - Rp 202.500\n2000 Robux - Rp 270.000\n5000 Robux - Rp 675.000\n10000 Robux - Rp 1.350.000\nMin Order 500 | Rate 135"}, "serverboost": {"title": "Server Boost", "emoji": "📁", "items": "1 BULAN\n2x Boost - Rp 25.000\n4x Boost - Rp 40.000\n6x Boost - Rp 55.000\n14x Boost - Rp 120.000\n3 BULAN\n2x Boost - Rp 35.000\n4x Boost - Rp 60.000\n6x Boost - Rp 85.000\n14x Boost - Rp 165.000\n20x Boost - Rp 200.000"}, "nitro": {"title": "Nitro Boost - Via Login", "emoji": "📁", "items": "Nitro Boost 1 Bulan - HABIS\nNitro Boost 3 Bulan - Rp 35.000"}, "robloxplus": {"title": "Roblox Plus", "emoji": "📁", "items": "Roblox Plus - Chat Admin Untuk Harga"}, "offsale": {"title": "Item Offsale", "emoji": "📁", "items": "Evil Clown Mask - Rp 130.000\nDelinquent Demon - Rp 230.000\nDoggy Backpack - Rp 75.000\nFlaming Hot Chip Head - Rp 105.000\nSparkling Robux Shades - Rp 80.000\nKnife Crown - Rp 45.000\nPlasma Wings - Rp 370.000\nHorus Wings - Rp 420.000\nBubbler Headphones - Rp 3.500.000"}, "limited": {"title": "Item Limited 8-BIT", "emoji": "📁", "items": "Royal Crown - Rp 2.300.000\nHp Bar - Rp 850.000\nTabby Cat - Rp 750.000\nExtra - Rp 700.000\nCoin - Rp 700.000"}, "jasabot": {"title": "Jasa Buat Bot", "emoji": "📁", "items": "SIMPLE - Rp 25.000\nMEDIUM - Rp 50.000\nFULL - Rp 100.000\nPREMIUM - Rp 150.000\nSULTAN - Rp 250.000\nGOD - Rp 500.000"}, "jasasetup": {"title": "Jasa Setup DC", "emoji": "📁", "items": "SIMPLE - Rp 25.000\nMEDIUM - Rp 50.000\nFULL - Rp 100.000\nPREMIUM - Rp 150.000\nSULTAN - Rp 250.000"}, "perbaikidc": {"title": "Perbaiki DC Dan Tambah Sistem", "emoji": "📁", "items": "Perbaiki Biasa - Rp 15.000\nPerbaiki Susah - Rp 50.000\nTambah Simple - Rp 15.000\nTambah Sedang - Rp 30.000\nTambah Banyak - Rp 50.000"}}
def load_pl():
    try:
        d = json.load(open(PL_FILE))
        if not isinstance(d, dict) or len(d) == 0:
            json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2); return PRICELIST_DEFAULT
        return {k: {"title": v.get("title") or k.upper(), "emoji": v.get("emoji") or "📁", "items": v.get("items") or "Barang baru - Rp 0"} for k, v in d.items() if isinstance(v, dict)}
    except:
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2); return PRICELIST_DEFAULT
def save_pl(d):
    try: json.dump(d, open(PL_FILE, "w"), indent=2)
    except Exception as e: log_error("SAVE_PL", e)
for f, default in [(PL_FILE, PRICELIST_DEFAULT), (EMOJI_FILE, EMOJI_DEFAULT), (CFG_FILE, CFG_DEFAULT), (PAY_FILE, PAY_DEFAULT), (STOCK_FILE, STOCK_DEFAULT), (PROMO_FILE, PROMO_DEFAULT)]:
    if not os.path.exists(f):
        try: json.dump(default, open(f, "w"), indent=2)
        except: pass
def cnt(f):
    try: return json.load(open(f))["count"]
    except: return 0
def save_cnt(f, n):
    try: json.dump({"count": n}, open(f, "w"))
    except: pass
def nxt(f):
    n = cnt(f) + 1; save_cnt(f, n); return n
def get_level_data(uid):
    d = jload(LEVEL_FILE, {}); return d.get(str(uid), {"xp": 0, "level": 1, "coins": 0, "daily": None, "orders": 0, "total_spent": 0})
def save_level_data(uid, data):
    d = jload(LEVEL_FILE, {}); d[str(uid)] = data; jsave(LEVEL_FILE, d); return data
def add_xp(uid, amount):
    d = get_level_data(uid); d["xp"] += amount; need = d["level"] * 100; leveled = False
    while d["xp"] >= need:
        d["xp"] -= need; d["level"] += 1; need = d["level"] * 100; leveled = True
    save_level_data(uid, d); return d, leveled
def get_coins(uid): return get_level_data(uid).get("coins", 0)
def add_coins(uid, n):
    d = get_level_data(uid); d["coins"] = d.get("coins", 0) + n; save_level_data(uid, d); return d["coins"]
def get_afk(uid): return jload(AFK_FILE, {}).get(str(uid))
def set_afk(uid, reason):
    d = jload(AFK_FILE, {}); d[str(uid)] = {"reason": reason, "time": now_str()}; jsave(AFK_FILE, d)
def del_afk(uid):
    d = jload(AFK_FILE, {})
    if str(uid) in d: del d[str(uid)]; jsave(AFK_FILE, d)
def get_warns(uid): return jload(WARN_FILE, {}).get(str(uid), [])
def add_warn(uid, reason, by):
    d = jload(WARN_FILE, {}); lst = d.get(str(uid), []); lst.append({"reason": reason, "by": by, "time": now_str()}); d[str(uid)] = lst; jsave(WARN_FILE, d); return len(lst)
def is_blacklisted(uid): return str(uid) in jload(BLACKLIST_FILE, [])
def add_blacklist(uid):
    d = jload(BLACKLIST_FILE, [])
    if str(uid) not in d: d.append(str(uid)); jsave(BLACKLIST_FILE, d)
def remove_blacklist(uid):
    d = jload(BLACKLIST_FILE, [])
    if str(uid) in d: d.remove(str(uid)); jsave(BLACKLIST_FILE, d)
def add_order(uid, produk, nominal):
    d = jload(ORDER_FILE, []); d.append({"user": str(uid), "produk": produk, "nominal": nominal, "time": now_str(), "status": "done"}); jsave(ORDER_FILE, d); return len(d)
def get_orders(uid): return [o for o in jload(ORDER_FILE, []) if o["user"] == str(uid)]
def calc_price(base, disc): return int(base * (100 - disc) / 100)
def format_rp(n): return f"Rp {int(n):,}".replace(",", ".")
def parse_rp(s):
    try: return int(s.replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "").replace(" ", "").strip())
    except: return 0
ticket_data = {}
music_queue = []
music_current = None
music_vc = None
async def music_play_next(ctx):
    global music_current, music_vc
    if not music_queue:
        music_current = None; return
    url, title = music_queue.pop(0); music_current = title
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch1:{url}", download=False)
            audio_url = info['entries'][0]['url']
        source = discord.FFmpegPCMAudio(audio_url, before_options='-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', options='-vn')
        music_vc.play(source, after=lambda e: asyncio.run_coroutine_threadsafe(music_play_next(ctx), bot.loop))
        await ctx.send(f"🎶 Lagi muter: **{title}**")
    except Exception as e:
        print(e); await music_play_next(ctx)
def make_vouch_embed(num, buyer, produk, rating, ulasan, seller, tid):
    stars = "⭐" * max(1, min(5, rating))
    e = discord.Embed(title=f"🧾 Vouch #{num}", description=f"━━━━━━━━━━━━━━━━━━━━\n\n👤 Pelanggan: {buyer}\n➕ Layanan Produk: {produk}\n⭐ Ratting: {stars} ( {rating} / 5 )\n🌟 Ulasan: {ulasan}\n🛡️ Seller / Staff: {seller}\n🎫 ID Tiket: {tid}\n\n━━━━━━━━━━━━━━━━━━━━", color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} - Terima Kasih Sudah Percaya!"); return e
def make_rep_embed(num, buyer, produk, nominal, tgl):
    e = discord.Embed(title=f"{E('reputation')} PESANAN SELESAI - {CFG('shop_name')}", description=f"{E('testi')} No Testi: MIPI-{num}\n{E('buyer')} Pembeli: {buyer}\n{E('produk')} Produk: {produk}\n{E('nominal')} Nominal: Rp {nominal}\n{E('tanggal')} Tanggal: {tgl}\n{E('status')} Status: Done", color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=CFG("shop_name")); return e
def make_ticket_panel_layout():
    layout = discord.ui.LayoutView()
    try: container = discord.ui.Container(accent_color=PINK, spacing=discord.Spacing.small)
    except: container = discord.ui.Container(accent_color=PINK)
    container.add_item(discord.ui.TextDisplay("# **🎫 PUSAT TIKET • MIPI STORE**"))
    container.add_item(discord.ui.TextDisplay("Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan transaksi resmi **MIPI STORE**."))
    try: container.add_item(discord.ui.Separator(spacing=discord.Spacing.small, divider=True))
    except: pass
    container.add_item(discord.ui.TextDisplay("🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*"))
    try: container.add_item(discord.ui.Separator(spacing=discord.Spacing.small, divider=True))
    except: pass
    container.add_item(discord.ui.ActionRow(TicketOpenButton()))
    layout.add_item(container); return layout
class TicketOpenButton(discord.ui.Button):
    def __init__(self): super().__init__(label="Buka Tiket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="ticket_open_new")
    async def callback(self, i):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("TICKET_OPEN", e)
def make_ticket_panel():
    return discord.Embed(title="🎫 PUSAT TIKET • MIPI STORE", description="Tiket ini digunakan khusus untuk melakukan pemesanan produk dan bantuan layanan transaksi resmi **MIPI STORE**.\n\n🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*", color=PINK)
def make_welcome_embed(member):
    e = discord.Embed(title=f"👋 {CFG('welcome_text')}", description=f"Halo {member.mention}, selamat datang di {CFG('shop_name')}!\n\n🔥 Robux Termurah dan Teraman!\n💎 Nitro - Boost - Item Limited - Jasa Bot\n⭐ 100 persen Aman, Fast Respon, Banyak Testi!", color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} - Member ke-{member.guild.member_count}"); return e
def make_topsultan_embed():
    level_data = jload(LEVEL_FILE, {}); orders = jload(ORDER_FILE, [])
    totals2 = {}
    for uid, d in level_data.items():
        if int(d.get("total_spent", 0)) > 0: totals2[str(uid)] = int(d.get("total_spent", 0))
    for o in orders:
        uid = str(o.get("user", ""))
        if uid and uid not in totals2: totals2[uid] = int(parse_rp(str(o.get("nominal", "0"))))
    totals = totals2
    sorted_sultan = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:10]
    total_all = sum(totals.values()); total_tx = len(orders)
    if not sorted_sultan:
        desc = "━━━━━━━━━━━━━━━━━━━━\n\n**Belum Ada Sultan**\n> Jadilah Sultan pertama!\n\n"
    else:
        medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
        lines = []
        for idx, (uid, tot) in enumerate(sorted_sultan):
            medal = medals[idx] if idx < len(medals) else f"{idx+1}."
            title = "👑 LEGEND" if tot >= 5000000 else "👑 SULTAN" if tot >= 1000000 else "💎 VIP" if tot >= 500000 else "⭐ MEMBER"
            lines.append(f"{medal} <@{uid}> - **Rp {tot:,}** - {title}".replace(",", "."))
        desc = "━━━━━━━━━━━━━━━━━━━━\n\n" + "\n".join(lines) + "\n\n"
    desc += f"📊 **TOTAL ALL TIME**\n💰 **Rp {total_all:,}**\n🧾 **{total_tx} Transaksi • 👥 {len(totals)} Sultan**\n\n⭐ **LEVEL**\n🔥 LEGEND - 5jt+\n👑 SULTAN - 1jt+\n\n━━━━━━━━━━━━━━━━━━━━".replace(",", ".")
    e = discord.Embed(title="👑 TOP SULTAN • HALL OF FAME", description=f"✦ **{CFG('shop_name')} — LEGENDARY BUYERS** ✦\n*Tidak pernah reset.*\n\n{desc}", color=GOLD)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} • Top Sultan • All Time | {datetime.now().strftime('%m/%d/%y, %I:%M %p')}"); return e
def make_shop_status_embed():
    c = load_cfg(); is_open = c.get("shop_status", "open") == "open"
    if is_open:
        e = discord.Embed(title="🟢 STATUS SHOP — BUKA", description=f"✦ **{c['shop_name']} SEDANG BUKA!** ✦\n\n━━━━━━━━━━━━━━━━━━━━\n\n🟢 **STATUS:** **BUKA**\n🕐 **JAM BUKA:** {c.get('open_time','08:00')} - {c.get('close_time','23:00')} WIB\n⚡ **RESPON:** Fast Respon!\n\n✅ **BISA ORDER SEKARANG!**\nKetik `!ticket` / klik tombol di `#ticket` buat order!\n\n━━━━━━━━━━━━━━━━━━━━", color=0x57F287)
        e.set_footer(text=f"{c['shop_name']} • BUKA • Silahkan Order!")
    else:
        reason = c.get("status_reason", "")
        e = discord.Embed(title="🔴 STATUS SHOP — TUTUP", description=f"✦ **{c['shop_name']} SEDANG TUTUP** ✦\n\n━━━━━━━━━━━━━━━━━━━━\n\n🔴 **STATUS:** **TUTUP**\n🕐 **BUKA LAGI:** Besok {c.get('open_time','08:00')} WIB\n💤 **RESPON:** Slow Respon / Besok Dibalas\n\n{f'📝 **ALASAN:** {reason}\n\n' if reason else ''}❌ **BELUM BISA ORDER**\nTiket masih bisa dibuka, tapi diproses besok ya!\n\n━━━━━━━━━━━━━━━━━━━━", color=0xED4245)
        e.set_footer(text=f"{c['shop_name']} • TUTUP • Buka Lagi Besok!")
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
def make_operational_embed():
    c = load_cfg(); is_open = c.get("shop_status", "open") == "open"
    if is_open:
        e = discord.Embed(title="⏰ OPERATIONAL TIME — MIPI STORE", description=f"✦ **JADWAL OPERASIONAL HARI INI** ✦\n\n━━━━━━━━━━━━━━━━━━━━\n\n🌞 **HARI INI: BUKA**\n🕗 **OPEN:** {c.get('open_time','08:00')} WIB\n🕚 **CLOSE:** {c.get('close_time','23:00')} WIB\n⚡ **STATUS:** Melayani Order!\n\n📦 **YANG DILAYANI:**\n> Robux Send / Vilog / Payout\n> Nitro - Boost - Item Limited\n> Jasa Bot & Setup DC\n\n💬 **Admin Online & Fast Respon!**\n\n━━━━━━━━━━━━━━━━━━━━", color=0x5865F2)
        e.set_footer(text=f"{c['shop_name']} • Buka {c.get('open_time','08:00')} - {c.get('close_time','23:00')} WIB • Gas Order!")
    else:
        reason = c.get("status_reason", "")
        e = discord.Embed(title="🌙 OPERATIONAL TIME — TUTUP", description=f"✦ **TOKO SEDANG ISTIRAHAT** ✦\n\n━━━━━━━━━━━━━━━━━━━━\n\n🌙 **HARI INI: TUTUP**\n🕗 **BUKA LAGI:** Besok {c.get('open_time','08:00')} WIB\n💤 **STATUS:** Admin Istirahat\n\n{f'📝 **ALASAN:** {reason}\n\n' if reason else ''}📌 **YANG BISA DILAKUKAN:**\n> Liat-liat `!pricelist` dulu\n> Siapin list orderan besok\n> Buka tiket, biar besok langsung diproses!\n\n⏳ **Mohon Bersabar Ya!**\n\n━━━━━━━━━━━━━━━━━━━━", color=0x2B2D31)
        e.set_footer(text=f"{c['shop_name']} • TUTUP • Buka Lagi Besok {c.get('open_time','08:00')} WIB")
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
async def send_status_to_both():
    try:
        ch1 = bot.get_channel(STATUS_SHOP_CHANNEL_ID)
        if ch1 is None:
            try: ch1 = await bot.fetch_channel(STATUS_SHOP_CHANNEL_ID)
            except: ch1 = None
        if ch1: await ch1.send(embed=make_shop_status_embed())
    except Exception as e: log_error("SEND_STATUS", e)
    try:
        ch2 = bot.get_channel(OPERATIONAL_CHANNEL_ID)
        if ch2 is None:
            try: ch2 = await bot.fetch_channel(OPERATIONAL_CHANNEL_ID)
            except: ch2 = None
        if ch2: await ch2.send(embed=make_operational_embed())
    except Exception as e: log_error("SEND_OPERATIONAL", e)
def make_order_embed(): return discord.Embed(title=f"🛒 CARA ORDER - {CFG('shop_name')}", description="1. Buka Tiket\nKlik tombol Buka Tiket / ketik !ticket\n\n2. Isi Form\nIsi produk + jumlah yang mau dibeli\n\n3. Bayar\nKetik !pay buat liat pembayaran, TF, kirim bukti di tiket!\n\n4. Tunggu Diproses\nAdmin langsung proses!", color=PINK)
def make_pay_embed():
    p = load_pay()
    e = discord.Embed(title=f"💳 PEMBAYARAN - {CFG('shop_name')}", description=f"**Scan QRIS di bawah ini ya!**\n\n📱 **Nama QRIS:** {p['qris_name']}\n🏦 **Pastikan nama penerima benar sebelum TF!**\n\n━━━━━━━━━━━━━━━━━━━━\n\n⚠️ **PENTING - KALO NOMINAL LEBIH DARI 800K:**\n**Bagi 2 aja biar ga limit!**\n\nContoh:\n> Total **Rp 1.000.000** = **Rp 500.000 + Rp 500.000**\n> Total **Rp 1.600.000** = **Rp 800.000 + Rp 800.000**\n> Total **Rp 2.000.000** = **Rp 1.000.000 + Rp 1.000.000**\n\nKirim **2 bukti TF** di tiket ya!\n\n━━━━━━━━━━━━━━━━━━━━\n\n✅ Abis TF, langsung kirim bukti di tiket!\n❌ Jangan TF sebelum admin konfirmasi!", color=GREEN)
    if p.get("qris_url"): e.set_image(url=p["qris_url"])
    e.set_footer(text=f"{CFG('shop_name')} - Scan QRIS Di Bawah Ini!"); return e
def make_stock_embed():
    s = load_stock(); txt = "\n".join([f"📦 {k.upper()} - {v} stok" for k, v in s.items()])
    e = discord.Embed(title=f"📦 STOCK - {CFG('shop_name')}", description=txt, color=BLUE)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
def make_promo_embed():
    promos = load_promo(); txt = "\n".join([f"🎉 {p['code']} - Diskon {p['disc']} persen - {p['desc']}" for p in promos])
    return discord.Embed(title=f"🎉 PROMO - {CFG('shop_name')}", description=txt, color=GOLD)
def make_help_embed(): return discord.Embed(title=f"❓ HELP - {CFG('shop_name')}", description="BELANJA:\n!pricelist !pay !stock !promo !order !ticket !status\n\nMUSIK SPOTIFY:\n!play !skip !stop !queue !join\n\nLAINNYA:\n!daily !profile !info !ping !help\n\nADMIN:\n!panel !open !close !setjam !addstock !addpromo !warn !blacklist !clear !topsultan !addsultan", color=PINK)
def make_info_embed(guild): return discord.Embed(title=f"ℹ️ INFO SERVER - {guild.name}", description=f"Member: {guild.member_count}\nDibuat: {guild.created_at.strftime('%d/%m/%Y')}\nOwner: {guild.owner}\nToko: {CFG('shop_name')}\nTotal Tiket: {cnt(TICKET_FILE)}\nTotal Vouch: {cnt(VOUCH_FILE)}", color=BLUE)
def make_profile_embed(user):
    d = get_level_data(user.id)
    e = discord.Embed(title=f"👤 PROFILE - {user.display_name}", description=f"Level: {d['level']}\nXP: {d['xp']} / {d['level']*100}\nCoins: {d['coins']}\nOrders: {d.get('orders', 0)}\nTotal Belanja: Rp {d.get('total_spent', 0):,}\nWarns: {len(get_warns(user.id))}".replace(",", "."), color=PURPLE)
    try: e.set_thumbnail(url=user.display_avatar.url)
    except: pass
    return e
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound): return
    log_error("PREFIX", error)
    try: await ctx.send("Ada error, coba lagi ya!", delete_after=10)
    except: pass
@bot.event
async def on_member_join(member):
    try:
        if not CFG("welcome_on"): return
        ch = bot.get_channel(WELCOME_CHANNEL_ID)
        if ch is None:
            try: ch = await bot.fetch_channel(WELCOME_CHANNEL_ID)
            except: ch = None
        if ch: await ch.send(content=f"👋 {member.mention} baru join!", embed=make_welcome_embed(member), view=WelcomeView())
        if CFG("dm_promo_on"):
            try:
                e = discord.Embed(title=f"👋 Halo {member.display_name}! Selamat Datang di {CFG('shop_name')}!", description=f"{CFG('promo_text')}\n\n🔥 Robux Send Mulai Rp 15.500!\nPayout Rate 135!\nNitro 3 Bulan Rp 35.000!", color=PINK)
                if CFG("banner"): e.set_image(url=CFG("banner"))
                await member.send(embed=e, view=WelcomeView())
            except: pass
        add_coins(member.id, CFG("join_reward"))
    except Exception as e: log_error("WELCOME", e)
@bot.event
async def on_message(msg):
    try:
        if msg.author.bot: return
        if is_blacklisted(msg.author.id): return
        d, leveled = add_xp(msg.author.id, random.randint(1, 5))
        if leveled:
            try: await msg.channel.send(f"🎉 {msg.author.mention} naik ke Level {d['level']}! +100 Coins!", delete_after=10)
            except: pass
            add_coins(msg.author.id, 100)
        afk = get_afk(msg.author.id)
        if afk:
            del_afk(msg.author.id); await msg.channel.send(f"👋 Welcome back {msg.author.mention}! AFK dimatikan.", delete_after=5)
        for u in msg.mentions:
            a = get_afk(u.id)
            if a: await msg.channel.send(f"💤 {u.mention} lagi AFK: {a['reason']} - {a['time']}", delete_after=10)
        await bot.process_commands(msg)
    except Exception as e: log_error("ON_MESSAGE", e)
@bot.event
async def on_member_remove(member):
    try:
        ch = bot.get_channel(WELCOME_CHANNEL_ID)
        if ch: await ch.send(f"👋 {member.display_name} keluar dari server. Bye bye!", delete_after=30)
    except: pass
class WelcomeView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Lihat Pricelist", style=discord.ButtonStyle.primary, emoji="🏷️", custom_id="welcome_pricelist")
    async def p(self, i, b):
        try:
            lay = make_pricelist_layout()
            if lay: await i.response.send_message(view=lay, ephemeral=True)
            else: await i.response.send_message(embed=make_pricelist_fallback(), view=PricelistFallbackView(), ephemeral=True)
        except: pass
    @discord.ui.button(label="Buka Tiket / Order", style=discord.ButtonStyle.success, emoji="🎫", custom_id="welcome_ticket")
    async def t(self, i, b):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("WELCOME_TICKET", e)
    @discord.ui.button(label="Lihat Pembayaran", style=discord.ButtonStyle.secondary, emoji="💳", custom_id="welcome_pay")
    async def pay(self, i, b):
        try: await i.response.send_message(embed=make_pay_embed(), view=PayView(), ephemeral=True)
        except: pass
    @discord.ui.button(label="Cara Order", style=discord.ButtonStyle.secondary, emoji="🛒", custom_id="welcome_order")
    async def o(self, i, b):
        try: await i.response.send_message(embed=make_order_embed(), ephemeral=True)
        except: pass
class PayView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.success, emoji="🎫", custom_id="pay_ticket")
    async def t(self, i, b):
        try: await i.response.send_modal(TicketFormModal())
        except: pass
    @discord.ui.button(label="Cara Order", style=discord.ButtonStyle.secondary, emoji="🛒", custom_id="pay_order")
    async def o(self, i, b):
        try: await i.response.send_message(embed=make_order_embed(), ephemeral=True)
        except: pass
class ReviewStarsView(discord.ui.View):
    def __init__(self, rep_num, produk, nominal):
        super().__init__(timeout=None); self.rep_num = rep_num; self.produk = produk; self.nominal = nominal
    @discord.ui.button(label="5 - Sempurna!", style=discord.ButtonStyle.success, emoji="⭐", custom_id="rev_5")
    async def s5(self, i, b): await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 5))
    @discord.ui.button(label="4 - Bagus", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="rev_4")
    async def s4(self, i, b): await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 4))
    @discord.ui.button(label="3 - Lumayan", style=discord.ButtonStyle.secondary, emoji="⭐", custom_id="rev_3")
    async def do3(self, i, b): await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 3))
    @discord.ui.button(label="1-2 - Kurang", style=discord.ButtonStyle.danger, emoji="⭐", custom_id="rev_low")
    async def slow(self, i, b): await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 2))
class ReviewUlasanModal(discord.ui.Modal, title="Kasih Ulasan Yuk!"):
    def __init__(self, rep_num, produk, nominal, rating):
        super().__init__(); self.rep_num = rep_num; self.produk = produk; self.nominal = nominal; self.rating = rating
        self.ulasan = discord.ui.TextInput(label="Ulasan Kamu", placeholder="Contoh: Fast banget, admin ramah!", required=True, max_length=200); self.add_item(self.ulasan)
    async def on_submit(self, i):
        try:
            num = nxt(VOUCH_FILE); e = make_vouch_embed(num, i.user.mention, self.produk, self.rating, self.ulasan.value, "Rafii", f"#MIPI-{self.rep_num}")
            ch = bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try: ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except: ch = None
            if ch:
                await ch.send(embed=e); await i.response.send_message(f"Makasih udah kasih rating {self.rating}! Vouch ke-post di <#{VOUCH_CHANNEL_ID}>! +50 Coins!", ephemeral=True)
            else:
                await i.response.send_message(f"ERROR: Channel vouch ID {VOUCH_CHANNEL_ID} gak ketemu!", ephemeral=True); return
            add_coins(i.user.id, 50)
        except Exception as e: log_error("REVIEW_MODAL", e)
async def send_dm_review(user_id, rep_num, produk, nominal):
    try:
        if not CFG("dm_review_on"): return
        user = bot.get_user(user_id)
        if user is None:
            try: user = await bot.fetch_user(user_id)
            except: return
        e = discord.Embed(title="Pesanan Kamu Selesai! Kasih Rating Yuk!", description=f"Pesanan {produk} (Rp {nominal}) udah selesai!\n\nKlik bintang di bawah!", color=PINK)
        if CFG("banner"): e.set_image(url=CFG("banner"))
        await user.send(embed=e, view=ReviewStarsView(rep_num, produk, nominal))
    except Exception as e: log_error("DM_REVIEW", e)
class TicketFormModal(discord.ui.Modal, title="Formulir Pemesanan Tiket"):
    jenis = discord.ui.TextInput(label="Jenis Produk", placeholder="Contoh: Nitro Boost", required=True, max_length=100)
    jumlah = discord.ui.TextInput(label="Jumlah Produk", placeholder="1", default="1", required=True, max_length=10)
    catatan = discord.ui.TextInput(label="Catatan Tambahan", placeholder="Tuliskan catatan jika ada...", required=False, style=discord.TextStyle.paragraph, max_length=1000)
    async def on_submit(self, i):
        try: await create_ticket_new(i, self.jenis.value, self.jumlah.value, self.catatan.value)
        except Exception as e: log_error("TICKET_MODAL", e)
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="ticket_open_new")
    async def open_ticket(self, i, b):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("TICKET_OPEN", e)
class DoneModal(discord.ui.Modal, title="Pesanan Selesai - Reputation"):
    produk = discord.ui.TextInput(label="Produk", placeholder="Contoh: Payout (20Kx)", required=True, max_length=100)
    nominal = discord.ui.TextInput(label="Nominal", placeholder="Contoh: 2300000", required=True, max_length=50)
    link_foto = discord.ui.TextInput(label="Link Foto Bukti", placeholder="Paste link foto bukti disini", required=True, max_length=500)
    async def on_submit(self, i):
        try:
            await i.response.defer(ephemeral=False); data = ticket_data.get(i.channel.id)
            if not data: return await i.followup.send("Data ticket gak ketemu!", ephemeral=True)
            raw = self.nominal.value.replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "").replace(" ", "").strip()
            try: nominal_str = f"{int(raw):,}".replace(",", ".")
            except: nominal_str = self.nominal.value
            data["rep_produk"] = self.produk.value; data["rep_nominal"] = nominal_str; data["rep_link_foto"] = self.link_foto.value.strip()
            await i.followup.send(f"Produk: {self.produk.value}\nNominal: {nominal_str}\nLangsung kirim reputation + DM review!", ephemeral=False)
            await send_reputation_and_close(i.channel, i.user, [], link_foto=data["rep_link_foto"])
        except Exception as e: log_error("DONE_MODAL", e)
async def send_reputation_and_close(channel, closer, attachments, link_foto=""):
    try:
        data = ticket_data.get(channel.id)
        if not data: return
        rep_num = nxt(REP_FILE); tgl = datetime.now().strftime("%m/%d/%y")
        e = make_rep_embed(rep_num, f"<@{data['user']}>", data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"), tgl)
        if link_foto: e.set_image(url=link_foto)
        rep_ch = bot.get_channel(REPUTATION_CHANNEL_ID)
        if rep_ch is None:
            try: rep_ch = await bot.fetch_channel(REPUTATION_CHANNEL_ID)
            except: rep_ch = None
        if rep_ch: await rep_ch.send(embed=e)
        await send_dm_review(data['user'], rep_num, data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"))
        add_order(data['user'], data.get("rep_produk", data['jenis']), parse_rp(data.get("rep_nominal", "0")))
        d = get_level_data(data['user']); d["orders"] = d.get("orders", 0) + 1; d["total_spent"] = d.get("total_spent", 0) + parse_rp(data.get("rep_nominal", "0")); save_level_data(data['user'], d); add_coins(data['user'], 100)
        now = datetime.now(); dur = now - data["created"]; jam = int(dur.total_seconds() // 3600); menit = int((dur.total_seconds() % 3600) // 60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch = None
        if log_ch:
            le = discord.Embed(title=f"LOG TIKET - MIPI-{data['num']}", color=BLUE)
            le.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False); le.add_field(name="Ditutup Oleh", value=f"{closer.mention}", inline=False); le.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False); le.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False); le.add_field(name="Durasi", value=f"{jam} Jam {menit} Menit", inline=False); le.add_field(name="Produk", value=f"{data.get('rep_produk', data['jenis'])}", inline=False); le.add_field(name="Jumlah", value=f"{data['jumlah']}", inline=False); le.add_field(name="Total", value=f"Rp {data.get('rep_nominal', '0')}", inline=False); le.add_field(name="Catatan", value=f"{data['catatan'] or '-'}", inline=False)
            await log_ch.send(embed=le)
        await channel.send(f"Reputation MIPI-{rep_num} terkirim! Tiket ditutup dalam 5 detik..."); await asyncio.sleep(5)
        try: await channel.delete()
        except: pass
    except Exception as e: log_error("SEND_REP_CLOSE", e)
async def close_ticket_logic(i, data):
    try:
        try:
            if not i.response.is_done(): await i.response.defer(ephemeral=True)
        except: pass
        now = datetime.now(); dur = now - data["created"]; jam = int(dur.total_seconds() // 3600); menit = int((dur.total_seconds() % 3600) // 60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch = None
        if log_ch:
            e = discord.Embed(title=f"LOG TIKET - MIPI-{data['num']}", color=BLUE)
            e.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False); e.add_field(name="Ditutup Oleh", value=f"{i.user.mention}", inline=False); e.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False); e.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False); e.add_field(name="Durasi", value=f"{jam} Jam {menit} Menit", inline=False); e.add_field(name="Produk", value=f"{data['jenis']}", inline=False); e.add_field(name="Jumlah", value=f"{data['jumlah']}", inline=False)
            await log_ch.send(embed=e)
        await i.channel.send("Tiket ditutup, menghapus channel dalam 5 detik..."); await asyncio.sleep(5)
        try: await i.channel.delete()
        except: pass
    except Exception as e: log_error("CLOSE_TICKET", e)
class TicketControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket", style=discord.ButtonStyle.secondary, emoji="🔒", custom_id="ticket_close_new")
    async def close_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_ctx(i): return await i.response.send_message("Admin only!", ephemeral=True)
            await i.response.defer(ephemeral=True); await close_ticket_logic(i, data)
        except Exception as e: log_error("TICKET_CLOSE", e)
    @discord.ui.button(label="Klaim Tiket", style=discord.ButtonStyle.primary, emoji="🛡️", custom_id="ticket_claim_new")
    async def claim_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_ctx(i): return await i.response.send_message("Admin only!", ephemeral=True)
            if data.get("claimed_by"): return await i.response.send_message(f"Udah di klaim sama <@{data['claimed_by']}>!", ephemeral=True)
            data["claimed_by"] = i.user.id; b.label = f"Diklaim: {i.user.display_name}"; b.disabled = True
            await i.response.send_message(f"Ticket di klaim oleh {i.user.mention}!", ephemeral=False)
            try: await i.message.edit(view=self)
            except: pass
        except Exception as e: log_error("CLAIM", e)
    @discord.ui.button(label="Done", style=discord.ButtonStyle.success, emoji="✅", custom_id="ticket_done_new")
    async def done_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_ctx(i): return await i.response.send_message("Admin only!", ephemeral=True)
            await i.response.send_modal(DoneModal())
        except Exception as e: log_error("DONE_BTN", e)
async def create_ticket_new(i, jenis, jumlah, catatan):
    try:
        if is_blacklisted(i.user.id): return await i.response.send_message("Kamu di blacklist!", ephemeral=True)
        await i.response.defer(ephemeral=True); g = i.guild
        cat = bot.get_channel(TICKET_CATEGORY_ID)
        if cat is None:
            try: cat = await bot.fetch_channel(TICKET_CATEGORY_ID)
            except: cat = None
        if cat is None: cat = await g.create_category(CFG("ticket_category"))
        num = nxt(TICKET_FILE); ch = await g.create_text_channel(f"ticket-{num}", category=cat)
        await ch.set_permissions(g.default_role, view_channel=False); await ch.set_permissions(i.user, view_channel=True, send_messages=True, read_message_history=True)
        ticket_data[ch.id] = {"num": num, "user": i.user.id, "jenis": jenis, "jumlah": jumlah, "catatan": catatan, "created": datetime.now(), "claimed_by": None}
        e = discord.Embed(title=f"🎫 Tiket MIPI-{num} - {CFG('shop_name')}", description=f"━━━━━━━━━━━━━━━━━━━━\n\n👋 Halo {i.user.mention}, selamat datang!\n\nTerima kasih sudah order di **{CFG('shop_name')}**!\nStaff akan segera melayani kamu.\n\n🛒 **Detail Pesanan:**\n> ➕ **Produk:** {jenis}\n> 🔢 **Jumlah:** {jumlah}\n> 📝 **Catatan:**\n> {catatan if catatan else '-'}\n\n⏳ **Mohon ditunggu ya, jangan spam tag!**\n\n━━━━━━━━━━━━━━━━━━━━", color=PINK)
        if CFG("banner"): e.set_image(url=CFG("banner"))
        e.set_footer(text=f"Tiket ID: MIPI-{num} | Pembuat: {i.user.name}"); e.timestamp = datetime.now()
        await ch.send(content=f"{i.user.mention} membuka tiket!", embed=e, view=TicketControlView())
        await i.followup.send(f"Tiket kamu dibuat! {ch.mention}", ephemeral=True)
    except Exception as e: log_error("CREATE_TICKET", e)
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d = load_pl(); opts = [discord.SelectOption(label=v.get("title", k.upper())[:100], value=k, description="Klik buat liat harga") for k, v in d.items()]
        super().__init__(placeholder="Pilih Kategori Produk (Robux / Akun)", options=opts, custom_id="pl_select_v2")
    async def callback(self, i):
        try:
            d = load_pl()[self.values[0]]; e = discord.Embed(title=f"{d.get('emoji', '📁')} {d.get('title', '')} - {CFG('shop_name')}", description=f"{d.get('items', '')}\n\nHarga sewaktu-waktu dapat berubah mengikuti rate pasar.", color=DARK)
            if CFG("banner"): e.set_image(url=CFG("banner"))
            await i.response.send_message(embed=e, ephemeral=True)
        except Exception as e: log_error("PL_SELECT", e)
def make_pricelist_layout():
    try:
        text = f"DAFTAR HARGA ROBUX - {CFG('shop_name')}\nSilakan pilih kategori produk pada menu dropdown di bawah:\nHarga sewaktu-waktu dapat berubah mengikuti rate pasar."
        layout = discord.ui.LayoutView()
        try: container = discord.ui.Container(accent_color=DARK, spacing=discord.Spacing.small)
        except: container = discord.ui.Container(accent_color=DARK)
        container.add_item(discord.ui.TextDisplay(text))
        if CFG("banner"): container.add_item(discord.ui.MediaGallery(discord.MediaGalleryItem(media=CFG("banner"))))
        container.add_item(discord.ui.ActionRow(PricelistSelect())); layout.add_item(container); return layout
    except Exception as e: log_error("PL_LAYOUT", e); return None
def make_pricelist_fallback():
    e = discord.Embed(title=f"DAFTAR HARGA ROBUX - {CFG('shop_name')}", description="Silakan pilih kategori produk pada menu dropdown di bawah:", color=DARK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
class PricelistFallbackView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None); self.add_item(PricelistSelect())
class GiveawayView(discord.ui.View):
    def __init__(self, gid): super().__init__(timeout=None); self.gid = gid
    @discord.ui.button(label="Ikut Giveaway", style=discord.ButtonStyle.success, emoji="🎁", custom_id="give_join")
    async def join(self, i, b):
        try:
            d = jload(GIVE_FILE, {}); g = d.get(str(self.gid))
            if not g: return await i.response.send_message("Giveaway gak ketemu!", ephemeral=True)
            if i.user.id in g["joined"]: return await i.response.send_message("Udah join!", ephemeral=True)
            g["joined"].append(i.user.id); d[str(self.gid)] = g; jsave(GIVE_FILE, d)
            await i.response.send_message(f"Kamu join giveaway {g['prize']}! Total: {len(g['joined'])} orang!", ephemeral=True)
        except Exception as e: log_error("GIVE_JOIN", e)
class GiveawayModal(discord.ui.Modal, title="Buat Giveaway"): pass
def make_mega_panel_embed():
    c = load_cfg(); p = load_pay()
    return discord.Embed(title=f"PANEL PENGATURAN MEGA - {c['shop_name']}", description=f"Halo Raf!\nSemua pengaturan ada di sini!\n\nSTATUS:\nBanner: ON | Welcome: {'ON' if c['welcome_on'] else 'OFF'}\nDM Promo: {'ON' if c['dm_promo_on'] else 'OFF'} | DM Review: {'ON' if c['dm_review_on'] else 'OFF'}\nToko: {c['shop_name']} | Shop: {c.get('shop_status','open').upper()} | Jam: {c.get('open_time','08:00')}-{c.get('close_time','23:00')}", color=PINK)
class MegaPanelView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Edit Harga", style=discord.ButtonStyle.primary, emoji="✏️", custom_id="mega_edit_harga")
    async def b1(self, i, b): await i.response.send_modal(EditHargaModal())
    @discord.ui.button(label="Tambah Jualan", style=discord.ButtonStyle.success, emoji="➕", custom_id="mega_tambah")
    async def b2(self, i, b): await i.response.send_modal(TambahJualanModal())
    @discord.ui.button(label="Tambah Kategori", style=discord.ButtonStyle.primary, emoji="📁", custom_id="mega_kategori")
    async def b3(self, i, b): await i.response.send_modal(TambahKategoriModal())
    @discord.ui.button(label="Hapus Kategori", style=discord.ButtonStyle.danger, emoji="🗑️", custom_id="mega_hapus_kat")
    async def b4(self, i, b): await i.response.send_modal(HapusKategoriModal())
    @discord.ui.button(label="Reset Pricelist", style=discord.ButtonStyle.danger, emoji="🔄", custom_id="mega_reset_pl")
    async def b5(self, i, b): json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2); await i.response.send_message("Pricelist di reset!", ephemeral=True)
    @discord.ui.button(label="Ganti Banner", style=discord.ButtonStyle.secondary, emoji="🖼️", custom_id="mega_banner")
    async def b6(self, i, b): await i.response.send_modal(GantiBannerModal())
    @discord.ui.button(label="Ganti Nama Toko", style=discord.ButtonStyle.secondary, emoji="🏪", custom_id="mega_nama")
    async def b7(self, i, b): await i.response.send_modal(GantiNamaTokoModal())
    @discord.ui.button(label="Ganti Emoji Kategori", style=discord.ButtonStyle.secondary, emoji="😍", custom_id="mega_emoji_kat")
    async def b9(self, i, b): await i.response.send_modal(GantiEmojiKategoriModal())
    @discord.ui.button(label="Toggle Welcome", style=discord.ButtonStyle.primary, emoji="👋", custom_id="mega_welcome")
    async def b11(self, i, b):
        c = load_cfg(); c["welcome_on"] = not c["welcome_on"]; save_cfg(c); await i.response.send_message(f"Welcome: {'ON' if c['welcome_on'] else 'OFF'}", ephemeral=True)
    @discord.ui.button(label="Toggle DM Promo", style=discord.ButtonStyle.primary, emoji="📩", custom_id="mega_dm_promo")
    async def b12(self, i, b):
        c = load_cfg(); c["dm_promo_on"] = not c["dm_promo_on"]; save_cfg(c); await i.response.send_message(f"DM Promo: {'ON' if c['dm_promo_on'] else 'OFF'}", ephemeral=True)
    @discord.ui.button(label="Toggle DM Review", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="mega_dm_review")
    async def b13(self, i, b):
        c = load_cfg(); c["dm_review_on"] = not c["dm_review_on"]; save_cfg(c); await i.response.send_message(f"DM Review: {'ON' if c['dm_review_on'] else 'OFF'}", ephemeral=True)
    @discord.ui.button(label="Kirim Pricelist", style=discord.ButtonStyle.success, emoji="🏷️", custom_id="mega_kirim_pl")
    async def b14(self, i, b):
        try:
            await i.response.send_message("Pricelist dikirim!", ephemeral=True); lay = make_pricelist_layout()
            if lay: await i.channel.send(view=lay)
            else: await i.channel.send(embed=make_pricelist_fallback(), view=PricelistFallbackView())
        except Exception as e: log_error("MEGA_PL", e)
    @discord.ui.button(label="Kirim Ticket Panel", style=discord.ButtonStyle.success, emoji="🎫", custom_id="mega_kirim_ticket")
    async def b15(self, i, b):
        try:
            await i.response.send_message("Ticket panel dikirim!", ephemeral=True)
            try: await i.channel.send(view=make_ticket_panel_layout())
            except: await i.channel.send(embed=make_ticket_panel(), view=TicketView())
        except Exception as e: log_error("MEGA_TICKET", e)
    @discord.ui.button(label="Kirim Welcome Test", style=discord.ButtonStyle.success, emoji="👋", custom_id="mega_welcome_test")
    async def b16(self, i, b): await i.response.send_message("Welcome test dikirim!", ephemeral=True); await i.channel.send(embed=make_welcome_embed(i.user), view=WelcomeView())
    @discord.ui.button(label="Kirim Pay Panel", style=discord.ButtonStyle.success, emoji="💳", custom_id="mega_kirim_pay")
    async def b29(self, i, b): await i.response.send_message("Pay panel dikirim!", ephemeral=True); await i.channel.send(embed=make_pay_embed(), view=PayView())
    @discord.ui.button(label="Kirim Cara Order", style=discord.ButtonStyle.success, emoji="🛒", custom_id="mega_kirim_order")
    async def b30(self, i, b): await i.response.send_message("Cara order dikirim!", ephemeral=True); await i.channel.send(embed=make_order_embed(), view=WelcomeView())
    @discord.ui.button(label="Kirim Top Sultan", style=discord.ButtonStyle.success, emoji="👑", custom_id="mega_kirim_sultan")
    async def b33(self, i, b): await i.response.send_message("Top Sultan dikirim!", ephemeral=True); await i.channel.send(embed=make_topsultan_embed())
    @discord.ui.button(label="Kirim Status Shop", style=discord.ButtonStyle.success, emoji="🟢", custom_id="mega_kirim_status")
    async def b40(self, i, b): await i.response.send_message("Status dikirim!", ephemeral=True); await send_status_to_both()
    @discord.ui.button(label="Tambah Stock", style=discord.ButtonStyle.primary, emoji="📦", custom_id="mega_addstock")
    async def b31(self, i, b): await i.response.send_modal(AddStockModal())
    @discord.ui.button(label="Tambah Promo", style=discord.ButtonStyle.success, emoji="🎉", custom_id="mega_addpromo")
    async def b32(self, i, b): await i.response.send_modal(AddPromoModal())
    @discord.ui.button(label="Maintenance ON/OFF", style=discord.ButtonStyle.danger, emoji="🛠️", custom_id="mega_maint")
    async def b34(self, i, b):
        c = load_cfg(); c["maintenance"] = not c.get("maintenance", False); save_cfg(c); await i.response.send_message(f"Maintenance: {'ON' if c['maintenance'] else 'OFF'}", ephemeral=True)
    @discord.ui.button(label="NEXT HALAMAN 2 >>", style=discord.ButtonStyle.success, emoji="➡️", custom_id="mega_next")
    async def bnext(self, i, b): await i.response.edit_message(embed=make_mega_panel_embed(), view=MegaPanelView2())
class MegaPanelView2(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="<< BACK", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="mega_back")
    async def bback(self, i, b): await i.response.edit_message(embed=make_mega_panel_embed(), view=MegaPanelView())
    @discord.ui.button(label="Broadcast Promo", style=discord.ButtonStyle.primary, emoji="📢", custom_id="mega_broadcast")
    async def b35(self, i, b): await i.response.send_modal(BroadcastModal())
    @discord.ui.button(label="Blacklist User", style=discord.ButtonStyle.danger, emoji="🚫", custom_id="mega_blacklist")
    async def b36(self, i, b): await i.response.send_modal(BlacklistModal())
    @discord.ui.button(label="Warn User", style=discord.ButtonStyle.danger, emoji="⚠️", custom_id="mega_warn")
    async def b37(self, i, b): await i.response.send_modal(WarnModal())
    @discord.ui.button(label="Kasih Coins", style=discord.ButtonStyle.success, emoji="🪙", custom_id="mega_coins")
    async def b38(self, i, b): await i.response.send_modal(GiveCoinsModal())
    @discord.ui.button(label="Ganti DANA", style=discord.ButtonStyle.primary, emoji="💙", custom_id="mega_dana")
    async def b24(self, i, b): await i.response.send_modal(GantiPayModal("dana", "DANA"))
    @discord.ui.button(label="Ganti OVO", style=discord.ButtonStyle.primary, emoji="💜", custom_id="mega_ovo")
    async def b25(self, i, b): await i.response.send_modal(GantiPayModal("ovo", "OVO"))
    @discord.ui.button(label="Ganti GOPAY", style=discord.ButtonStyle.success, emoji="💚", custom_id="mega_gopay")
    async def b26(self, i, b): await i.response.send_modal(GantiPayModal("gopay", "GOPAY"))
    @discord.ui.button(label="Ganti QRIS", style=discord.ButtonStyle.success, emoji="📱", custom_id="mega_qris")
    async def b27(self, i, b): await i.response.send_modal(GantiPayModal("qris_url", "QRIS Link Gambar"))
    @discord.ui.button(label="Ganti Bank", style=discord.ButtonStyle.secondary, emoji="🏦", custom_id="mega_bank")
    async def b28(self, i, b): await i.response.send_modal(GantiPayModal("bank", "Bank"))
    @discord.ui.button(label="Ganti Teks Welcome", style=discord.ButtonStyle.secondary, emoji="✏️", custom_id="mega_welcome_text")
    async def b21(self, i, b): await i.response.send_modal(GantiWelcomeModal())
    @discord.ui.button(label="Ganti Teks Promo", style=discord.ButtonStyle.secondary, emoji="✏️", custom_id="mega_promo_text")
    async def b22(self, i, b): await i.response.send_modal(GantiPromoModal())
    @discord.ui.button(label="Reset Config", style=discord.ButtonStyle.danger, emoji="⚠️", custom_id="mega_reset_cfg")
    async def b23(self, i, b): json.dump(CFG_DEFAULT, open(CFG_FILE, "w"), indent=2); await i.response.send_message("Config di reset!", ephemeral=True)
    @discord.ui.button(label="Lihat Statistik", style=discord.ButtonStyle.primary, emoji="📊", custom_id="mega_stat")
    async def b20(self, i, b): await i.response.send_message(f"Statistik {CFG('shop_name')}\nTotal Tiket: {cnt(TICKET_FILE)}\nTotal Vouch: {cnt(VOUCH_FILE)}\nTotal Reputation: {cnt(REP_FILE)}\nMember: {i.guild.member_count}", ephemeral=True)
class EditHargaModal(discord.ui.Modal, title="Edit Harga"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / payout / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Item", placeholder="Contoh: 100 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga Baru", placeholder="Contoh: Rp 14.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d:
                d[k]["items"] = "\n".join([f"{self.nama.value} - {self.harga.value}" if self.nama.value.lower() in l.lower() else l for l in d[k].get("items", "").split("\n")]); save_pl(d); await i.response.send_message(f"{self.nama.value} di {k} jadi {self.harga.value}!", ephemeral=True)
            else: await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e: log_error("EDIT_HARGA", e)
class TambahJualanModal(discord.ui.Modal, title="Tambah Jualan"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Barang", placeholder="Contoh: 2000 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga", placeholder="Contoh: Rp 260.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d: d[k]["items"] = d[k].get("items", "") + f"\n{self.nama.value} - {self.harga.value}"; save_pl(d); await i.response.send_message(f"Tambah {self.nama.value} - {self.harga.value} ke {k}!", ephemeral=True)
        except Exception as e: log_error("TAMBAH", e)
class TambahKategoriModal(discord.ui.Modal, title="Tambah Kategori Baru"):
    nama = discord.ui.TextInput(label="Nama Kategori", placeholder="Contoh: akun", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro", placeholder="Paste emoji disini", required=True)
    judul = discord.ui.TextInput(label="Judul Tampil", placeholder="Contoh: AKUN ROBLOX", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.nama.value.lower().replace(" ", "_"); d[k] = {"title": self.judul.value, "emoji": self.emoji.value, "items": "Barang baru - Rp 0"}; save_pl(d); await i.response.send_message(f"Kategori {self.judul.value} berhasil dibuat!", ephemeral=True)
        except Exception as e: log_error("TAMBAH_KAT", e)
class HapusKategoriModal(discord.ui.Modal, title="Hapus Kategori"):
    kategori = discord.ui.TextInput(label="Kategori yang mau dihapus", placeholder="Contoh: vilog", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d: del d[k]; save_pl(d); await i.response.send_message(f"Kategori {k} dihapus!", ephemeral=True)
            else: await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e: log_error("HAPUS_KAT", e)
class GantiBannerModal(discord.ui.Modal, title="Ganti Banner"):
    link = discord.ui.TextInput(label="Link Banner Baru", placeholder="Paste link gambar disini", required=True, max_length=500)
    async def on_submit(self, i):
        try: c = load_cfg(); c["banner"] = self.link.value.strip(); save_cfg(c); await i.response.send_message("Banner diganti!", ephemeral=True)
        except Exception as e: log_error("BANNER", e)
class GantiNamaTokoModal(discord.ui.Modal, title="Ganti Nama Toko"):
    nama = discord.ui.TextInput(label="Nama Toko Baru", placeholder="Contoh: MIPI STORE", required=True)
    async def on_submit(self, i):
        try: c = load_cfg(); c["shop_name"] = self.nama.value.strip(); save_cfg(c); await i.response.send_message(f"Nama toko jadi {self.nama.value}!", ephemeral=True)
        except Exception as e: log_error("NAMA_TOKO", e)
class GantiWelcomeModal(discord.ui.Modal, title="Ganti Teks Welcome"):
    teks = discord.ui.TextInput(label="Teks Welcome Baru", placeholder="Contoh: Selamat Datang di MIPI STORE!", required=True)
    async def on_submit(self, i):
        try: c = load_cfg(); c["welcome_text"] = self.teks.value; save_cfg(c); await i.response.send_message("Teks welcome diganti!", ephemeral=True)
        except Exception as e: log_error("WELCOME_TXT", e)
class GantiPromoModal(discord.ui.Modal, title="Ganti Teks Promo DM"):
    teks = discord.ui.TextInput(label="Teks Promo Baru", placeholder="Contoh: Lagi cari Robux murah?", required=True, style=discord.TextStyle.paragraph)
    async def on_submit(self, i):
        try: c = load_cfg(); c["promo_text"] = self.teks.value; save_cfg(c); await i.response.send_message("Teks promo diganti!", ephemeral=True)
        except Exception as e: log_error("PROMO_TXT", e)
class GantiEmojiKategoriModal(discord.ui.Modal, title="Ganti Emoji Kategori"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro Baru", placeholder="Paste emoji disini", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl(); k = self.kategori.value.lower()
            if k in d: d[k]["emoji"] = self.emoji.value; save_pl(d); await i.response.send_message(f"Emoji {k} diganti!", ephemeral=True)
            else: await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e: log_error("EMOJI_KAT", e)
class GantiPayModal(discord.ui.Modal, title="Ganti Pembayaran"):
    def __init__(self, key: str, label: str):
        super().__init__(); self.key = key; self.val = discord.ui.TextInput(label=f"{label} Baru", placeholder="Isi nomor / link baru", required=True, max_length=500); self.add_item(self.val)
    async def on_submit(self, i):
        try: d = load_pay(); d[self.key] = self.val.value.strip(); save_pay(d); await i.response.send_message(f"{self.key} diganti jadi {self.val.value}!", ephemeral=True)
        except Exception as e: log_error("PAY_MODAL", e)
class AddStockModal(discord.ui.Modal, title="Tambah Stock"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    jumlah = discord.ui.TextInput(label="Jumlah Stock", placeholder="Contoh: 1000", required=True)
    async def on_submit(self, i):
        try: n = int(self.jumlah.value); total = add_stock(self.kategori.value.lower(), n); await i.response.send_message(f"Stock {self.kategori.value} sekarang {total}!", ephemeral=True)
        except Exception as e: log_error("ADDSTOCK", e)
class AddPromoModal(discord.ui.Modal, title="Tambah Promo"):
    code = discord.ui.TextInput(label="Kode Promo", placeholder="Contoh: GACOR20", required=True)
    disc = discord.ui.TextInput(label="Diskon persen", placeholder="Contoh: 20", required=True)
    desc = discord.ui.TextInput(label="Deskripsi", placeholder="Diskon 20 persen All Item", required=True)
    async def on_submit(self, i):
        try: d = load_promo(); d.append({"code": self.code.value.upper(), "disc": int(self.disc.value), "desc": self.desc.value, "active": True}); save_promo(d); await i.response.send_message(f"Promo {self.code.value} dibuat!", ephemeral=True)
        except Exception as e: log_error("ADDPROMO", e)
class BroadcastModal(discord.ui.Modal, title="Broadcast"):
    pesan = discord.ui.TextInput(label="Pesan Broadcast", placeholder="Contoh: Promo hari ini!", required=True, style=discord.TextStyle.paragraph)
    async def on_submit(self, i):
        try: await i.response.send_message("Broadcast dikirim ke channel ini!", ephemeral=True); await i.channel.send(embed=discord.Embed(title=f"PENGUMUMAN - {CFG('shop_name')}", description=self.pesan.value, color=GOLD))
        except Exception as e: log_error("BROADCAST", e)
class BlacklistModal(discord.ui.Modal, title="Blacklist User"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    alasan = discord.ui.TextInput(label="Alasan", placeholder="Penipu", required=True)
    async def on_submit(self, i):
        try: add_blacklist(self.uid.value); await i.response.send_message(f"<@{self.uid.value}> di blacklist! Alasan: {self.alasan.value}", ephemeral=True)
        except Exception as e: log_error("BLACKLIST", e)
class WarnModal(discord.ui.Modal, title="Warn User"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    alasan = discord.ui.TextInput(label="Alasan Warn", placeholder="Spam", required=True)
    async def on_submit(self, i):
        try: n = add_warn(self.uid.value, self.alasan.value, str(i.user.id)); await i.response.send_message(f"<@{self.uid.value}> di warn! Total warn: {n}", ephemeral=True)
        except Exception as e: log_error("WARN_MODAL", e)
class GiveCoinsModal(discord.ui.Modal, title="Kasih Coins"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    jumlah = discord.ui.TextInput(label="Jumlah Coins", placeholder="100", required=True)
    async def on_submit(self, i):
        try: total = add_coins(int(self.uid.value), int(self.jumlah.value)); await i.response.send_message(f"Coins <@{self.uid.value}> sekarang {total}!", ephemeral=True)
        except Exception as e: log_error("GIVECOINS", e)
@bot.command(name="panel")
async def panel_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!", delete_after=5)
        await ctx.send(embed=make_mega_panel_embed(), view=MegaPanelView()); await safe_delete(ctx.message)
    except Exception as e: log_error("PANEL_PREFIX", e)
@bot.command(name="pay")
async def pay_prefix(ctx):
    try: await ctx.send(embed=make_pay_embed(), view=PayView()); await safe_delete(ctx.message)
    except Exception as e: log_error("PAY_PREFIX", e)
@bot.command(name="dana")
async def dana_prefix(ctx):
    try: await ctx.send(f"DANA - {CFG('shop_name')}\nNomor: {PAY('dana')}\nNama: {PAY('dana_name')}"); await safe_delete(ctx.message)
    except Exception as e: log_error("DANA", e)
@bot.command(name="ovo")
async def ovo_prefix(ctx):
    try: await ctx.send(f"OVO - {CFG('shop_name')}\nNomor: {PAY('ovo')}\nNama: {PAY('ovo_name')}"); await safe_delete(ctx.message)
    except Exception as e: log_error("OVO", e)
@bot.command(name="gopay")
async def gopay_prefix(ctx):
    try: await ctx.send(f"GOPAY - {CFG('shop_name')}\nNomor: {PAY('gopay')}\nNama: {PAY('gopay_name')}"); await safe_delete(ctx.message)
    except Exception as e: log_error("GOPAY", e)
@bot.command(name="bank")
async def bank_prefix(ctx):
    try: await ctx.send(f"TRANSFER BANK - {CFG('shop_name')}\n{PAY('bank')}\n{PAY('bank2')}"); await safe_delete(ctx.message)
    except Exception as e: log_error("BANK", e)
@bot.command(name="order")
async def order_prefix(ctx):
    try: await ctx.send(embed=make_order_embed(), view=WelcomeView()); await safe_delete(ctx.message)
    except Exception as e: log_error("ORDER", e)
@bot.command(name="help")
async def help_prefix(ctx):
    try: await ctx.send(embed=make_help_embed())
    except Exception as e: log_error("HELP", e)
@bot.command(name="pricelist")
async def pricelist_prefix(ctx):
    try:
        lay = make_pricelist_layout()
        if lay: await ctx.send(view=lay)
        else: await ctx.send(embed=make_pricelist_fallback(), view=PricelistFallbackView())
    except Exception as e: log_error("PL_PREFIX", e); await ctx.send(embed=make_pricelist_fallback(), view=PricelistFallbackView())
    await safe_delete(ctx.message)
@bot.command(name="ticket")
async def ticket_prefix(ctx):
    try:
        try: await ctx.send(view=make_ticket_panel_layout())
        except Exception as e: log_error("TICKET_LAYOUT_FAIL", e); await ctx.send(embed=make_ticket_panel(), view=TicketView())
        await safe_delete(ctx.message)
    except Exception as e: log_error("TICKET_PREFIX", e)
@bot.command(name="topsultan")
async def topsultan_prefix(ctx):
    try: await ctx.send(embed=make_topsultan_embed()); await safe_delete(ctx.message)
    except Exception as e: log_error("TOPSULTAN", e)
@bot.command(name="addsultan")
async def addsultan_prefix(ctx, user: discord.Member = None, total: int = 0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if not user or total <= 0: return await ctx.send("Cara: !addsultan @user 1000000")
        d = get_level_data(user.id); d["total_spent"] = d.get("total_spent", 0) + total; d["orders"] = d.get("orders", 0) + 1; save_level_data(user.id, d)
        add_order(user.id, "Manual - Sultan", total)
        await ctx.send(f"✅ {user.mention} ditambah Rp {total:,} ke Top Sultan! Total sekarang Rp {d['total_spent']:,}!".replace(",", "."))
        await ctx.send(embed=make_topsultan_embed())
    except Exception as e: log_error("ADDSULTAN", e)
@bot.command(name="status")
async def status_prefix(ctx):
    try:
        await send_status_to_both(); await ctx.send(f"✅ Udah dikirim ke <#{STATUS_SHOP_CHANNEL_ID}> + <#{OPERATIONAL_CHANNEL_ID}>!", delete_after=5); await safe_delete(ctx.message)
    except Exception as e: log_error("STATUS", e)
@bot.command(name="operational")
async def operational_prefix(ctx):
    try: await ctx.send(embed=make_operational_embed())
    except Exception as e: log_error("OPERATIONAL", e)
@bot.command(name="open")
async def open_new_prefix(ctx, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        c = load_cfg(); c["shop_status"] = "open"; c["status_reason"] = ""; save_cfg(c)
        await send_status_to_both(); await ctx.send(f"@everyone 🟢 **{CFG('shop_name')} BUKA!** Gas order sekarang! Ketik `!ticket`!")
    except Exception as e: log_error("OPEN_NEW", e)
@bot.command(name="close")
async def close_new_prefix(ctx, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        c = load_cfg(); c["shop_status"] = "closed"; c["status_reason"] = alasan; save_cfg(c)
        await send_status_to_both(); await ctx.send(f"🔴 **{CFG('shop_name')} TUTUP!** {alasan if alasan else 'Buka lagi besok ya!'}")
    except Exception as e: log_error("CLOSE_NEW", e)
@bot.command(name="setjam")
async def setjam_prefix(ctx, buka: str = "08:00", tutup: str = "23:00"):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        c = load_cfg(); c["open_time"] = buka; c["close_time"] = tutup; save_cfg(c)
        await ctx.send(f"✅ Jam operasional jadi **{buka} - {tutup} WIB**!"); await send_status_to_both()
    except Exception as e: log_error("SETJAM", e)
@bot.command(name="ping")
async def ping_prefix(ctx):
    try: await ctx.send(f"Pong! Bot nyala | Server: {ctx.guild.name} | Member: {ctx.guild.member_count} | Ping: {round(bot.latency*1000)}ms")
    except Exception as e: log_error("PING", e)
@bot.command(name="info")
async def info_prefix(ctx):
    try: await ctx.send(embed=make_info_embed(ctx.guild))
    except Exception as e: log_error("INFO", e)
@bot.command(name="profile")
async def profile_prefix(ctx, user: discord.Member = None):
    try: u = user or ctx.author; await ctx.send(embed=make_profile_embed(u))
    except Exception as e: log_error("PROFILE", e)
@bot.command(name="daily")
async def daily_prefix(ctx):
    try:
        uid = ctx.author.id; d = get_level_data(uid)
        if d.get("daily") == today(): return await ctx.send("Daily udah di claim hari ini! Besok lagi ya!")
        d["daily"] = today(); save_level_data(uid, d); add_coins(uid, CFG("daily_reward")); add_xp(uid, 20)
        await ctx.send(f"Daily claimed! {ctx.author.mention} +{CFG('daily_reward')} Coins +20 XP!")
    except Exception as e: log_error("DAILY", e)
@bot.command(name="coin")
async def coin_prefix(ctx, user: discord.Member = None):
    try: u = user or ctx.author; await ctx.send(f"Coins {u.display_name}: {get_coins(u.id)}")
    except Exception as e: log_error("COIN", e)
@bot.command(name="stock")
async def stock_prefix(ctx):
    try: await ctx.send(embed=make_stock_embed())
    except Exception as e: log_error("STOCK", e)
@bot.command(name="promo")
async def promo_prefix(ctx, code: str = None):
    try:
        if code:
            p = check_promo(code)
            if p: await ctx.send(f"Promo {p['code']} AKTIF! Diskon {p['disc']} persen - {p['desc']}")
            else: await ctx.send("Promo gak ketemu / udah expired!")
        else: await ctx.send(embed=make_promo_embed())
    except Exception as e: log_error("PROMO", e)
@bot.command(name="cekpromo")
async def cekpromo_prefix(ctx, code: str):
    try: p = check_promo(code); await ctx.send(f"{code.upper()} - Diskon {p['disc']} persen - {p['desc']}" if p else "Promo gak ada!")
    except Exception as e: log_error("CEKPROMO", e)
@bot.command(name="calculator")
async def calc_prefix(ctx, harga: int = 100000, disc: int = 0):
    try: final = calc_price(harga, disc); await ctx.send(f"Harga: {format_rp(harga)} | Diskon: {disc} persen | Akhir: {format_rp(final)}")
    except Exception as e: log_error("CALC", e)
@bot.command(name="afk")
async def afk_prefix(ctx, *, alasan: str = "AFK"):
    try: set_afk(ctx.author.id, alasan); await ctx.send(f"{ctx.author.mention} AFK: {alasan}")
    except Exception as e: log_error("AFK_CMD", e)
@bot.command(name="orders")
async def orders_prefix(ctx):
    try:
        o = get_orders(ctx.author.id); txt = "\n".join([f"{x['produk']} - Rp {x['nominal']} - {x['time']}" for x in o[-5:]])
        await ctx.send(embed=discord.Embed(title="PESANAN KAMU", description=txt or "Belum ada pesanan!", color=BLUE))
    except Exception as e: log_error("ORDERS", e)
@bot.command(name="warns")
async def warns_prefix(ctx, user: discord.Member = None):
    try: u = user or ctx.author; w = get_warns(u.id); await ctx.send(f"Warns {u.display_name}: {len(w)}")
    except Exception as e: log_error("WARNS", e)
@bot.command(name="blacklist")
async def bl_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if not user: return await ctx.send("Cara: !blacklist @user")
        add_blacklist(user.id); await ctx.send(f"{user.mention} di blacklist!")
    except Exception as e: log_error("BL", e)
@bot.command(name="unblacklist")
async def unbl_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if not user: return await ctx.send("Cara: !unblacklist @user")
        remove_blacklist(user.id); await ctx.send(f"{user.mention} di unblacklist!")
    except Exception as e: log_error("UNBL", e)
@bot.command(name="warn")
async def warn_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if not user: return await ctx.send("Cara: !warn @user Spam")
        n = add_warn(user.id, alasan, str(ctx.author.id)); await ctx.send(f"{user.mention} di warn! Total: {n}")
    except Exception as e: log_error("WARN_CMD", e)
@bot.command(name="addstock")
async def addstock_prefix(ctx, kategori: str = "", jumlah: int = 0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        total = add_stock(kategori.lower(), jumlah); await ctx.send(f"Stock {kategori} sekarang {total}!")
    except Exception as e: log_error("ADDSTOCK_CMD", e)
@bot.command(name="addpromo")
async def addpromo_prefix(ctx, code: str = "", disc: int = 10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        d = load_promo(); d.append({"code": code.upper(), "disc": disc, "desc": f"Diskon {disc} persen", "active": True}); save_promo(d); await ctx.send(f"Promo {code.upper()} dibuat!")
    except Exception as e: log_error("ADDPROMO_CMD", e)
@bot.command(name="broadcast")
async def bc_prefix(ctx, *, pesan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        await ctx.send(embed=discord.Embed(title=f"PENGUMUMAN - {CFG('shop_name')}", description=pesan, color=GOLD))
    except Exception as e: log_error("BC", e)
@bot.command(name="say")
async def say_prefix(ctx, *, pesan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        await ctx.send(pesan); await safe_delete(ctx.message)
    except Exception as e: log_error("SAY", e)
@bot.command(name="clear")
async def clear_prefix(ctx, jumlah: int = 10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        await ctx.channel.purge(limit=jumlah + 1); await ctx.send(f"{jumlah} pesan dihapus!", delete_after=5)
    except Exception as e: log_error("CLEAR", e)
@bot.command(name="kick")
async def kick_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if user: await user.kick(reason=alasan); await ctx.send(f"{user.mention} di kick!")
    except Exception as e: log_error("KICK", e)
@bot.command(name="ban")
async def ban_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if user: await user.ban(reason=alasan); await ctx.send(f"{user.mention} di ban!")
    except Exception as e: log_error("BAN", e)
@bot.command(name="unban")
async def unban_prefix(ctx, *, name: str = ""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        bans = await ctx.guild.bans()
        for b in bans:
            if name.lower() in b.user.name.lower(): await ctx.guild.unban(b.user); return await ctx.send(f"{b.user} di unban!")
        await ctx.send("User gak ketemu di ban list!")
    except Exception as e: log_error("UNBAN", e)
@bot.command(name="timeout")
async def timeout_prefix(ctx, user: discord.Member = None, menit: int = 10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if user: await user.timeout(timedelta(minutes=menit)); await ctx.send(f"{user.mention} di timeout {menit} menit!")
    except Exception as e: log_error("TIMEOUT", e)
@bot.command(name="untimeout")
async def untimeout_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if user: await user.timeout(None); await ctx.send(f"{user.mention} di unmute!")
    except Exception as e: log_error("UNTIMEOUT", e)
@bot.command(name="givecoins")
async def givecoins_prefix(ctx, user: discord.Member = None, jumlah: int = 0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        if user: total = add_coins(user.id, jumlah); await ctx.send(f"Coins {user.mention} sekarang {total}!")
    except Exception as e: log_error("GIVECOINS_CMD", e)
@bot.command(name="reset-pricelist")
async def reset_pl_cmd(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!", delete_after=5)
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2); await ctx.send("Pricelist di reset!")
    except Exception as e: log_error("RESET", e)
@bot.command(name="avatar")
async def avatar_prefix(ctx, user: discord.Member = None):
    try: u = user or ctx.author; await ctx.send(embed=discord.Embed(title=f"Avatar {u.display_name}", color=PINK).set_image(url=u.display_avatar.url))
    except Exception as e: log_error("AVATAR", e)
@bot.command(name="banner")
async def banner_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="Banner MIPI STORE", color=PINK).set_image(url=CFG("banner")))
    except Exception as e: log_error("BANNER_CMD", e)
@bot.command(name="invite")
async def invite_prefix(ctx):
    try: await ctx.send("Invite MIPI STORE: https://discord.gg/mipistore\nInvite teman kamu, dapet 200 Coins!")
    except Exception as e: log_error("INVITE", e)
@bot.command(name="rules")
async def rules_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="PERATURAN - MIPI STORE", description="1. Dilarang menipu / scam\n2. Dilarang spam\n3. Hormati admin dan member lain\n4. Jangan TF sebelum admin konfirmasi\n5. Bukti TF wajib dikirim di tiket\n\nLanggar = Warn / Ban!", color=RED))
    except Exception as e: log_error("RULES", e)
@bot.command(name="maintenance")
async def maint_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        c = load_cfg(); c["maintenance"] = not c.get("maintenance", False); save_cfg(c); await ctx.send(f"Maintenance: {'ON' if c['maintenance'] else 'OFF'}")
    except Exception as e: log_error("MAINT", e)
@bot.command(name="welcome")
async def welcome_prefix(ctx):
    try: await ctx.send(embed=make_welcome_embed(ctx.author), view=WelcomeView())
    except Exception as e: log_error("WELCOME_CMD", e)
@bot.command(name="giveaway")
async def giveaway_prefix(ctx, *, hadiah: str = "100 Robux"):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        gid = nxt(GIVE_FILE); d = jload(GIVE_FILE, {}); d[str(gid)] = {"prize": hadiah, "host": str(ctx.author.id), "joined": [], "time": now_str(), "menit": 60}; jsave(GIVE_FILE, d)
        await ctx.send(embed=discord.Embed(title=f"GIVEAWAY - {hadiah}", description=f"Host: {ctx.author.mention}\nDurasi: 60 menit\n\nKlik tombol di bawah buat ikut!", color=GOLD), view=GiveawayView(gid))
    except Exception as e: log_error("GIVEAWAY_CMD", e)
@bot.command(name="endgiveaway")
async def endgiveaway_prefix(ctx, gid: int = 0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("Admin only!")
        d = jload(GIVE_FILE, {}); g = d.get(str(gid))
        if not g: return await ctx.send("Giveaway gak ketemu! Cek ID nya!")
        if not g["joined"]: return await ctx.send("Belum ada yang join!")
        win = random.choice(g["joined"]); await ctx.send(f"🎉 Giveaway {g['prize']} selesai! Pemenang: <@{win}>! Hubungi admin buat klaim!"); del d[str(gid)]; jsave(GIVE_FILE, d)
    except Exception as e: log_error("ENDGIVE", e)
@bot.command(name="play")
async def play_prefix(ctx, *, query=None):
    global music_vc
    try:
        if not query: return await ctx.send("Mau muter apa? Contoh: `!play https://open.spotify.com/track/xxx` / `!play dj snake`")
        if not music_vc or not music_vc.is_connected():
            if not ctx.author.voice: return await ctx.send("Join voice dulu bro!")
            music_vc = await ctx.author.voice.channel.connect(self_deaf=False, self_mute=False)
        title_search = query
        if "spotify.com" in query and sp:
            try:
                if "/track/" in query:
                    tid = query.split("/track/")[1].split("?")[0].split("/")[0]
                    t = sp.track(tid); title_search = f"{t['name']} {t['artists'][0]['name']}"
                    await ctx.send(f"✅ Spotify ketemu: **{t['name']}** - {t['artists'][0]['name']}")
                elif "/playlist/" in query:
                    pid = query.split("/playlist/")[1].split("?")[0].split("/")[0]
                    res = sp.playlist_tracks(pid, limit=30); c = 0
                    for item in res['items']:
                        tt = item['track']
                        if tt: music_queue.append((f"{tt['name']} {tt['artists'][0]['name']}", f"{tt['name']} - {tt['artists'][0]['name']}")); c += 1
                    await ctx.send(f"✅ Playlist ditambahin! {c} lagu!")
                    if not music_vc.is_playing(): await music_play_next(ctx)
                    return
            except Exception as e:
                print(e); return await ctx.send("❌ Link Spotify gak ketemu / Spotify API belum disetting!")
        elif "youtube.com" in query or "youtu.be" in query:
            return await ctx.send("❌ YouTube dimatiin! Pake Spotify aja!")
        music_queue.append((title_search, title_search))
        await ctx.send(f"✅ Ditambahin: **{title_search}**")
        if not music_vc.is_playing(): await music_play_next(ctx)
    except Exception as e: log_error("PLAY", e)
@bot.command(name="skip")
async def skip_prefix(ctx):
    try:
        if music_vc and music_vc.is_playing(): music_vc.stop(); await ctx.send("⏭️ Di-skip!")
        else: await ctx.send("Gak ada lagu!")
    except Exception as e: log_error("SKIP", e)
@bot.command(name="stop")
async def stop_prefix(ctx):
    try:
        music_queue.clear()
        if music_vc and music_vc.is_playing(): music_vc.stop()
        await ctx.send("⏹️ Musik berhenti, bot tetep nongkrong!")
    except Exception as e: log_error("STOP", e)
@bot.command(name="queue")
async def queue_prefix(ctx):
    try:
        if not music_queue and not music_current: return await ctx.send("Antrian kosong!")
        txt = f"🎶 **Now Playing:** {music_current}\n\n"
        for i, (u, t) in enumerate(music_queue[:10], 1): txt += f"{i}. {t}\n"
        await ctx.send(txt)
    except Exception as e: log_error("QUEUE", e)
@bot.command(name="join")
async def join_prefix(ctx):
    global music_vc
    try:
        if ctx.author.voice:
            if music_vc and music_vc.is_connected(): await music_vc.move_to(ctx.author.voice.channel)
            else: music_vc = await ctx.author.voice.channel.connect(self_deaf=False, self_mute=False)
            await ctx.send(f"✅ Join ke {ctx.author.voice.channel.name}!")
        else: await ctx.send("Join voice dulu!")
    except Exception as e: log_error("JOIN", e)
@bot.tree.command(name="ticket", description="Buka panel tiket MIPI STORE")
async def ticket_slash(interaction: discord.Interaction):
    try:
        try: await interaction.response.send_message(view=make_ticket_panel_layout())
        except: await interaction.response.send_message(embed=make_ticket_panel(), view=TicketView())
    except Exception as e: log_error("TICKET_SLASH", e)
@bot.tree.command(name="pricelist", description="Lihat pricelist MIPI STORE")
async def pricelist_slash(interaction: discord.Interaction):
    try:
        lay = make_pricelist_layout()
        if lay: await interaction.response.send_message(view=lay)
        else: await interaction.response.send_message(embed=make_pricelist_fallback(), view=PricelistFallbackView())
    except: await interaction.response.send_message(embed=make_pricelist_fallback(), view=PricelistFallbackView())
@bot.tree.command(name="panel", description="Buka Mega Panel Admin")
async def panel_slash(interaction: discord.Interaction):
    if not is_admin_ctx(interaction): return await interaction.response.send_message("Admin only!", ephemeral=True)
    await interaction.response.send_message(embed=make_mega_panel_embed(), view=MegaPanelView())
@bot.tree.command(name="topsultan", description="Lihat Top Sultan MIPI STORE")
async def topsultan_slash(interaction: discord.Interaction):
    await interaction.response.send_message(embed=make_topsultan_embed())
@bot.tree.command(name="status", description="Lihat Status Shop + Operational Time")
async def status_slash(interaction: discord.Interaction):
    await interaction.response.send_message("Mengirim ke 2 channel...", ephemeral=True); await send_status_to_both()
@bot.event
async def on_ready():
    global music_vc
    try:
        bot.add_view(TicketView()); bot.add_view(TicketControlView()); bot.add_view(MegaPanelView()); bot.add_view(MegaPanelView2()); bot.add_view(WelcomeView()); bot.add_view(PricelistFallbackView()); bot.add_view(PayView())
        await bot.tree.sync(); print(f"Bot online sebagai {bot.user}")
        await asyncio.sleep(2)
        if VOICE_CHANNEL_ID != 0:
            try:
                ch = bot.get_channel(VOICE_CHANNEL_ID)
                if ch is None: ch = await bot.fetch_channel(VOICE_CHANNEL_ID)
                if ch: music_vc = await ch.connect(self_deaf=False, self_mute=False); print(f"✅ AFK nongkrong di #{ch.name}")
            except Exception as e: print(f"AFK gagal: {e}")
    except Exception as e: log_error("ON_READY", e)
if __name__ == "__main__":
    try:
        if not TOKEN: print("DISCORD_TOKEN GAK KETEMU!")
        else: print("MIPI STORE Bot Starting..."); bot.run(TOKEN)
    except Exception as e: log_error("BOT_RUN", e)
