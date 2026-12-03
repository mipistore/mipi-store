import discord
from discord.ext import commands
import asyncio, json, os, traceback, random
from datetime import datetime, timedelta
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = 1577133772325781554
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.dm_messages = True
bot = commands.Bot(command_prefix="!", intents=intents)
ADMIN_IDS = [123456789012345678]
LOG_CHANNEL_ID = 1577221997166067754
VOUCH_CHANNEL_ID = 1561769924085686384
REPUTATION_CHANNEL_ID = 1577220129840955422
WELCOME_CHANNEL_ID = 1577133772325781554
BANNER_MIPI = "https://raw.githubusercontent.com/mipistore/mipi-music-bot/main/IMG_7920.jpeg"
def is_admin_ctx(ctx):
    return ctx.author.id in ADMIN_IDS or ctx.author.guild_permissions.administrator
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
    print(f"ERROR {t} {e}")
    traceback.print_exc()
def now_str():
    return datetime.now().strftime("%m/%d/%y %H:%M")
def today():
    return datetime.now().strftime("%Y-%m-%d")
def jload(f, default):
    try:
        return json.load(open(f))
    except:
        return default
def jsave(f, d):
    try:
        json.dump(d, open(f, "w"), indent=2)
    except Exception as e:
        log_error("JSAVE", e)
async def safe_delete(m):
    try:
        await m.delete()
    except:
        pass
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    log_error("PREFIX", error)
    try:
        await ctx.send("Ada error, coba lagi ya!", delete_after=10)
    except:
        pass
CFG_DEFAULT = {"banner": BANNER_MIPI, "welcome_on": True, "dm_promo_on": True, "dm_review_on": True, "welcome_text": "Selamat Datang di MIPI STORE!", "promo_text": "Halo! Lagi cari Robux murah dan aman? MIPI STORE tempatnya!", "ticket_category": "TICKET", "shop_name": "MIPI STORE", "maintenance": False, "join_reward": 50, "daily_reward": 100}
def load_cfg():
    try:
        d = json.load(open(CFG_FILE))
        for k, v in CFG_DEFAULT.items():
            if k not in d:
                d[k] = v
        return d
    except:
        json.dump(CFG_DEFAULT, open(CFG_FILE, "w"), indent=2)
        return CFG_DEFAULT
def save_cfg(d):
    try:
        json.dump(d, open(CFG_FILE, "w"), indent=2)
    except Exception as e:
        log_error("SAVE_CFG", e)
def CFG(k):
    return load_cfg().get(k, CFG_DEFAULT.get(k))
PAY_DEFAULT = {"qris_url": BANNER_MIPI, "qris_name": "MIPI STORE", "dana": "0812-XXXX-XXXX", "dana_name": "Rafii", "ovo": "0812-XXXX-XXXX", "ovo_name": "Rafii", "gopay": "0812-XXXX-XXXX", "gopay_name": "Rafii", "bank": "BCA - 1234567890 a.n Rafii", "bank2": "DANA - 0812XXXXXXX a.n Rafii", "pulsa": "0812-XXXX-XXXX (Telkomsel)", "shopeepay": "0812-XXXX-XXXX", "note": "Kirim bukti TF ke tiket! Jangan TF sebelum admin konfirmasi! Cek nama penerima sebelum TF!"}
def load_pay():
    try:
        d = json.load(open(PAY_FILE))
        for k, v in PAY_DEFAULT.items():
            if k not in d:
                d[k] = v
        return d
    except:
        json.dump(PAY_DEFAULT, open(PAY_FILE, "w"), indent=2)
        return PAY_DEFAULT
def save_pay(d):
    try:
        json.dump(d, open(PAY_FILE, "w"), indent=2)
    except Exception as e:
        log_error("SAVE_PAY", e)
def PAY(k):
    return load_pay().get(k, PAY_DEFAULT.get(k, "-"))
EMOJI_DEFAULT = {"ticket": "🎫", "close": "🔒", "claim": "🛡️", "done": "✅", "pricelist": "🏷️", "vouch": "📌", "vouch_star": "⭐", "reputation": "⭐", "buyer": "👤", "produk": "➕", "nominal": "🪙", "tanggal": "📅", "status": "✅", "testi": "🎫", "thanks": "🌟"}
def load_emoji():
    try:
        d = json.load(open(EMOJI_FILE))
        for k, v in EMOJI_DEFAULT.items():
            if k not in d:
                d[k] = v
        return d
    except:
        json.dump(EMOJI_DEFAULT, open(EMOJI_FILE, "w"), indent=2)
        return EMOJI_DEFAULT
def save_emoji(d):
    try:
        json.dump(d, open(EMOJI_FILE, "w"), indent=2)
    except:
        pass
def E(k):
    try:
        return load_emoji().get(k, EMOJI_DEFAULT.get(k, "✨"))
    except:
        return "✨"
STOCK_DEFAULT = {"vilog": 10000, "send": 10000, "payout": 5000, "nitro": 5, "offsale": 20, "limited": 10, "serverboost": 100, "robloxplus": 50, "jasabot": 999, "jasasetup": 999, "perbaikidc": 999}
def load_stock():
    return jload(STOCK_FILE, STOCK_DEFAULT)
def save_stock(d):
    jsave(STOCK_FILE, d)
def add_stock(k, n):
    d = load_stock()
    d[k] = d.get(k, 0) + n
    save_stock(d)
    return d[k]
PROMO_DEFAULT = [{"code": "MIPI10", "disc": 10, "desc": "Diskon 10 persen All Item", "active": True}, {"code": "WELCOME20", "disc": 20, "desc": "Diskon 20 persen Buat Member Baru", "active": True}, {"code": "GACOR15", "disc": 15, "desc": "Diskon 15 persen Gacor", "active": True}]
def load_promo():
    return jload(PROMO_FILE, PROMO_DEFAULT)
def save_promo(d):
    jsave(PROMO_FILE, d)
def check_promo(code):
    for p in load_promo():
        if p["code"].lower() == code.lower() and p.get("active", True):
            return p
    return None
PRICELIST_DEFAULT = {"vilog": {"title": "Robux Vilog", "emoji": "📁", "items": "100 Robux - Rp 18.500\n200 Robux - Rp 35.000\n300 Robux - Rp 51.000\n400 Robux - Rp 68.000\n500 Robux - Rp 80.000\n600 Robux - Rp 97.000\n700 Robux - Rp 114.000\n800 Robux - Rp 132.000\n900 Robux - Rp 151.000\n1000 Robux - Rp 160.000\n1500 Robux - Rp 245.000\n2000 Robux - Rp 310.000\n5000 Robux - Rp 775.000\n10000 Robux - Rp 1.500.000"}, "send": {"title": "Robux Send", "emoji": "📁", "items": "100 Robux - Rp 15.500\n200 Robux - Rp 31.000\n300 Robux - Rp 46.500\n400 Robux - Rp 62.000\n500 Robux - Rp 73.000\n600 Robux - Rp 88.000\n700 Robux - Rp 108.000\n800 Robux - Rp 118.000\n900 Robux - Rp 133.000\n1000 Robux - Rp 145.000\n1500 Robux - Rp 218.000\n2000 Robux - Rp 290.000\n5000 Robux - Rp 725.000\n10000 Robux - Rp 1.450.000"}, "payout": {"title": "Robux Payout", "emoji": "📁", "items": "500 Robux - Rp 67.500\n1000 Robux - Rp 135.000\n1500 Robux - Rp 202.500\n2000 Robux - Rp 270.000\n5000 Robux - Rp 675.000\n10000 Robux - Rp 1.350.000\nMin Order 500 | Rate 135"}, "serverboost": {"title": "Server Boost", "emoji": "📁", "items": "1 BULAN\n2x Boost - Rp 25.000\n4x Boost - Rp 40.000\n6x Boost - Rp 55.000\n14x Boost - Rp 120.000\n3 BULAN\n2x Boost - Rp 35.000\n4x Boost - Rp 60.000\n6x Boost - Rp 85.000\n14x Boost - Rp 165.000\n20x Boost - Rp 200.000"}, "nitro": {"title": "Nitro Boost - Via Login", "emoji": "📁", "items": "Nitro Boost 1 Bulan - HABIS (Harga Asli Rp 20.000)\nNitro Boost 3 Bulan - Rp 35.000"}, "robloxplus": {"title": "Roblox Plus", "emoji": "📁", "items": "Roblox Plus - Chat Admin Untuk Harga\nFast dan Aman"}, "offsale": {"title": "Item Offsale", "emoji": "📁", "items": "BEST SELLER\nEvil Clown Mask - Rp 130.000\nDelinquent Demon - Rp 230.000\nDoggy Backpack - Rp 75.000\nFlaming Hot Chip Head - Rp 105.000\nSparkling Robux Shades - Rp 80.000\nCATALOG\nKnife Crown - Rp 45.000\nMardi Gras Steampunk Mask - Rp 70.000\nCyberpunk Wolf Hat - Rp 120.000\nHungry Orca - Rp 40.000\nRaven Hunter Hood - Rp 50.000\nVoid Sheep Shoulder Pet - Rp 30.000\nClutch Missile Launcher - Rp 45.000\nArsenal Bundle - Rp 160.000\nFreaky Ply Face - Rp 25.000\nVirtual Nomad Bundle - Rp 30.000\nWorld Zero Void Sheep Bundle - Rp 75.000\nTech Head Hat - Rp 150.000\nFuturistic Mech Sled - Rp 70.000\nTiki Shoulder Buddy - Rp 125.000\nIrradiated Sea Monster Hood - Rp 170.000\nPlasma Wings - Rp 370.000\nHorus Wings - Rp 420.000\nQuartz Bird - Rp 430.000\nExclusive Bananadier Skin - Rp 450.000\nRavenous Witch Hat - Rp 820.000\nPREMIUM\nSnow Covered Ice Wings - Rp 650.000\nBlue Steel Mohawk Helmet - Rp 630.000\nAnubis Headdress - Rp 630.000\nLion Sallet - Rp 635.000\nThe Horse Fair Horse - Rp 630.000\nCoconut Pauldrons - Rp 950.000\nHovering UFO - Rp 1.100.000\nPeanut Butter and Jelly Hat - Rp 1.650.000\nBubbler Headphones - Rp 3.500.000"}, "limited": {"title": "Item Limited 8-BIT", "emoji": "📁", "items": "Royal Crown - Rp 2.300.000\nHp Bar - Rp 850.000\nTabby Cat - Rp 750.000\nExtra - Rp 700.000\nCoin - Rp 700.000\nALL ITEM CLEAN, BERGARANSI - READY"}, "jasabot": {"title": "Jasa Buat Bot", "emoji": "📁", "items": "SIMPLE - Rp 25.000\nMEDIUM - Rp 50.000\nFULL - Rp 100.000\nPREMIUM - Rp 150.000\nSULTAN - Rp 250.000\nGOD - Rp 500.000"}, "jasasetup": {"title": "Jasa Setup DC", "emoji": "📁", "items": "SIMPLE - Rp 25.000\nMEDIUM - Rp 50.000\nFULL - Rp 100.000\nPREMIUM - Rp 150.000\nSULTAN - Rp 250.000"}, "perbaikidc": {"title": "Perbaiki DC Dan Tambah Sistem", "emoji": "📁", "items": "PERBAIKI\nPerbaiki Biasa - Rp 15.000\nPerbaiki Susah - Rp 50.000\nTAMBAH SISTEM\nTambah Simple - Rp 15.000\nTambah Sedang - Rp 30.000\nTambah Banyak - Rp 50.000"}}
def load_pl():
    try:
        d = json.load(open(PL_FILE))
        if not isinstance(d, dict) or len(d) == 0:
            json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
            return PRICELIST_DEFAULT
        return {k: {"title": v.get("title") or k.upper(), "emoji": v.get("emoji") or "📁", "items": v.get("items") or "Barang baru - Rp 0"} for k, v in d.items() if isinstance(v, dict)}
    except:
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
        return PRICELIST_DEFAULT
def save_pl(d):
    try:
        json.dump(d, open(PL_FILE, "w"), indent=2)
    except Exception as e:
        log_error("SAVE_PL", e)
for f, default in [(PL_FILE, PRICELIST_DEFAULT), (EMOJI_FILE, EMOJI_DEFAULT), (CFG_FILE, CFG_DEFAULT), (PAY_FILE, PAY_DEFAULT), (STOCK_FILE, STOCK_DEFAULT), (PROMO_FILE, PROMO_DEFAULT)]:
    if not os.path.exists(f):
        try:
            json.dump(default, open(f, "w"), indent=2)
        except:
            pass
def cnt(f):
    try:
        return json.load(open(f))["count"]
    except:
        return 0
def save_cnt(f, n):
    try:
        json.dump({"count": n}, open(f, "w"))
    except:
        pass
def nxt(f):
    n = cnt(f) + 1
    save_cnt(f, n)
    return n
def get_level_data(uid):
    d = jload(LEVEL_FILE, {})
    return d.get(str(uid), {"xp": 0, "level": 1, "coins": 0, "daily": None, "orders": 0, "total_spent": 0})
def save_level_data(uid, data):
    d = jload(LEVEL_FILE, {})
    d[str(uid)] = data
    jsave(LEVEL_FILE, d)
    return data
def add_xp(uid, amount):
    d = get_level_data(uid)
    d["xp"] += amount
    need = d["level"] * 100
    leveled = False
    while d["xp"] >= need:
        d["xp"] -= need
        d["level"] += 1
        need = d["level"] * 100
        leveled = True
    save_level_data(uid, d)
    return d, leveled
def get_coins(uid):
    return get_level_data(uid).get("coins", 0)
def add_coins(uid, n):
    d = get_level_data(uid)
    d["coins"] = d.get("coins", 0) + n
    save_level_data(uid, d)
    return d["coins"]
def sub_coins(uid, n):
    d = get_level_data(uid)
    if d.get("coins", 0) < n:
        return False
    d["coins"] -= n
    save_level_data(uid, d)
    return True
def get_afk(uid):
    return jload(AFK_FILE, {}).get(str(uid))
def set_afk(uid, reason):
    d = jload(AFK_FILE, {})
    d[str(uid)] = {"reason": reason, "time": now_str()}
    jsave(AFK_FILE, d)
def del_afk(uid):
    d = jload(AFK_FILE, {})
    if str(uid) in d:
        del d[str(uid)]
        jsave(AFK_FILE, d)
def get_warns(uid):
    return jload(WARN_FILE, {}).get(str(uid), [])
def add_warn(uid, reason, by):
    d = jload(WARN_FILE, {})
    lst = d.get(str(uid), [])
    lst.append({"reason": reason, "by": by, "time": now_str()})
    d[str(uid)] = lst
    jsave(WARN_FILE, d)
    return len(lst)
def is_blacklisted(uid):
    return str(uid) in jload(BLACKLIST_FILE, [])
def add_blacklist(uid):
    d = jload(BLACKLIST_FILE, [])
    if str(uid) not in d:
        d.append(str(uid))
        jsave(BLACKLIST_FILE, d)
def remove_blacklist(uid):
    d = jload(BLACKLIST_FILE, [])
    if str(uid) in d:
        d.remove(str(uid))
        jsave(BLACKLIST_FILE, d)
def add_order(uid, produk, nominal):
    d = jload(ORDER_FILE, [])
    d.append({"user": str(uid), "produk": produk, "nominal": nominal, "time": now_str(), "status": "done"})
    jsave(ORDER_FILE, d)
    return len(d)
def get_orders(uid):
    return [o for o in jload(ORDER_FILE, []) if o["user"] == str(uid)]
def calc_price(base, disc):
    return int(base * (100 - disc) / 100)
def format_rp(n):
    return f"Rp {int(n):,}".replace(",", ".")
def parse_rp(s):
    try:
        return int(s.replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "").replace(" ", "").strip())
    except:
        return 0
ticket_data = {}
giveaway_data = {}
def make_vouch_embed(num, buyer, produk, rating, ulasan, seller, tid):
    stars = E("vouch_star") * max(1, min(5, rating))
    e = discord.Embed(title=f"{E('vouch')} VOUCH {num} - {CFG('shop_name')}", description=f"{E('buyer')} Pelanggan: {buyer}\n{E('produk')} Produk: {produk}\n{E('vouch_star')} Rating: {stars} ({rating} / 5)\n{E('thanks')} Ulasan: {ulasan}\n{E('claim')} Seller: {seller}\n{E('testi')} ID Tiket: {tid}", color=PINK)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} - Terima Kasih Sudah Percaya!")
    return e
def make_rep_embed(num, buyer, produk, nominal, tgl):
    e = discord.Embed(title=f"{E('reputation')} PESANAN SELESAI - {CFG('shop_name')}", description=f"{E('testi')} No Testi: MIPI-{num}\n{E('buyer')} Pembeli: {buyer}\n{E('produk')} Produk: {produk}\n{E('nominal')} Nominal: Rp {nominal}\n{E('tanggal')} Tanggal: {tgl}\n{E('status')} Status: Done", color=PINK)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    e.set_footer(text=CFG("shop_name"))
    return e
def make_ticket_panel():
    return discord.Embed(title=f"{E('ticket')} PUSAT TIKET - {CFG('shop_name')}", description=f"Tiket ini digunakan khusus untuk pemesanan produk dan bantuan layanan transaksi resmi {CFG('shop_name')}.\n\nKlik tombol Buka Tiket di bawah untuk memulai pesanan Anda.\nFast Respon - Aman - Terpercaya", color=DARK)
def make_welcome_embed(member):
    e = discord.Embed(title=f"👋 {CFG('welcome_text')}", description=f"Halo {member.mention}, selamat datang di {CFG('shop_name')}!\n\n🔥 Robux Termurah dan Teraman!\n💎 Nitro - Boost - Item Limited - Jasa Bot\n⭐ 100 persen Aman, Fast Respon, Banyak Testi!\n\nMau belanja? Klik tombol di bawah!", color=PINK)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} - Member ke-{member.guild.member_count}")
    return e
def make_topsultan_embed():
    e = discord.Embed(title=f"👑 TOP SULTAN - {CFG('shop_name')}", description="Daftar Sultan Teratas!\n\n🥇 1 - ...\n🥈 2 - ...\n🥉 3 - ...\n\nTerima kasih sudah jadi sultan!", color=PINK)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    return e
def make_order_embed():
    return discord.Embed(title=f"🛒 CARA ORDER - {CFG('shop_name')}", description="Gampang banget! Ikutin 3 langkah ini:\n\n1. Buka Tiket\nKlik tombol Buka Tiket / ketik !ticket\n\n2. Isi Form\nIsi produk + jumlah yang mau dibeli\n\n3. Bayar\nKetik !pay buat liat pembayaran, TF, kirim bukti di tiket!\n\n4. Tunggu Diproses\nAdmin langsung proses, cepet banget!\n\nLangsung order sekarang!", color=PINK)
def make_pay_embed():
    p = load_pay()
    e = discord.Embed(title=f"💳 PEMBAYARAN - {CFG('shop_name')}", description=f"Silakan pilih metode pembayaran di bawah:\n\n📱 QRIS (All Payment)\n{p['qris_name']} - Scan QR di bawah\n\n💙 DANA\n{p['dana']} a.n {p['dana_name']}\n\n💜 OVO\n{p['ovo']} a.n {p['ovo_name']}\n\n💚 GOPAY\n{p['gopay']} a.n {p['gopay_name']}\n\n🏦 TRANSFER BANK\n{p['bank']}\n{p['bank2']}\n\n🛍️ SHOPEEPAY\n{p['shopeepay']}\n\n📞 PULSA\n{p['pulsa']}\n\n{p['note']}", color=GREEN)
    if p.get("qris_url"):
        e.set_image(url=p["qris_url"])
    e.set_footer(text=f"{CFG('shop_name')} - Cek Nama Penerima Sebelum TF!")
    return e
def make_stock_embed():
    s = load_stock()
    txt = "\n".join([f"📦 {k.upper()} - {v} stok" for k, v in s.items()])
    e = discord.Embed(title=f"📦 STOCK - {CFG('shop_name')}", description=txt + "\n\nStock update otomatis!", color=BLUE)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    return e
def make_promo_embed():
    promos = load_promo()
    txt = "\n".join([f"🎉 {p['code']} - Diskon {p['disc']} persen - {p['desc']} - {'AKTIF' if p.get('active') else 'OFF'}" for p in promos])
    e = discord.Embed(title=f"🎉 PROMO - {CFG('shop_name')}", description=txt + "\n\nKetik !promo KODE buat cek promo!", color=GOLD)
    return e
def make_help_embed():
    return discord.Embed(title=f"❓ HELP - {CFG('shop_name')}", description="BELANJA:\n!pricelist !pay !stock !promo !order !ticket\n\nGIVEAWAY:\n!giveaway !endgiveaway\n\nLAINNYA:\n!daily !profile !info !ping !help\n\nADMIN:\n!panel !addstock !addpromo !warn !blacklist !clear", color=PINK)
def make_info_embed(guild):
    return discord.Embed(title=f"ℹ️ INFO SERVER - {guild.name}", description=f"Member: {guild.member_count}\nDibuat: {guild.created_at.strftime('%d/%m/%Y')}\nOwner: {guild.owner}\nToko: {CFG('shop_name')}\nTotal Tiket: {cnt(TICKET_FILE)}\nTotal Vouch: {cnt(VOUCH_FILE)}", color=BLUE)
def make_profile_embed(user):
    d = get_level_data(user.id)
    e = discord.Embed(title=f"👤 PROFILE - {user.display_name}", description=f"Level: {d['level']}\nXP: {d['xp']} / {d['level']*100}\nCoins: {d['coins']}\nOrders: {d.get('orders', 0)}\nTotal Belanja: Rp {d.get('total_spent', 0):,}\nWarns: {len(get_warns(user.id))}", color=PURPLE)
    try:
        e.set_thumbnail(url=user.display_avatar.url)
    except:
        pass
    return e
@bot.event
async def on_member_join(member):
    try:
        if not CFG("welcome_on"):
            return
        ch = bot.get_channel(WELCOME_CHANNEL_ID)
        if ch is None:
            try:
                ch = await bot.fetch_channel(WELCOME_CHANNEL_ID)
            except:
                ch = None
        if ch:
            await ch.send(content=f"👋 {member.mention} baru join! Selamat datang!", embed=make_welcome_embed(member), view=WelcomeView())
        if CFG("dm_promo_on"):
            try:
                e = discord.Embed(title=f"👋 Halo {member.display_name}! Selamat Datang di {CFG('shop_name')}!", description=f"{CFG('promo_text')}\n\n🔥 Promo Hari Ini:\nRobux Send Mulai Rp 15.500!\nPayout Rate 135!\nNitro 3 Bulan Cuma Rp 35.000!\n\nKetik !pay buat liat pembayaran, !ticket buat order!", color=PINK)
                if CFG("banner"):
                    e.set_image(url=CFG("banner"))
                await member.send(embed=e, view=WelcomeView())
            except:
                pass
        add_coins(member.id, CFG("join_reward"))
    except Exception as e:
        log_error("WELCOME", e)
@bot.event
async def on_message(msg):
    try:
        if msg.author.bot:
            return
        if is_blacklisted(msg.author.id):
            return
        d, leveled = add_xp(msg.author.id, random.randint(1, 5))
        if leveled:
            try:
                await msg.channel.send(f"🎉 {msg.author.mention} naik ke Level {d['level']}! +100 Coins!", delete_after=10)
            except:
                pass
            add_coins(msg.author.id, 100)
        afk = get_afk(msg.author.id)
        if afk:
            del_afk(msg.author.id)
            await msg.channel.send(f"👋 Welcome back {msg.author.mention}! AFK dimatikan.", delete_after=5)
        for u in msg.mentions:
            a = get_afk(u.id)
            if a:
                await msg.channel.send(f"💤 {u.mention} lagi AFK: {a['reason']} - {a['time']}", delete_after=10)
        await bot.process_commands(msg)
    except Exception as e:
        log_error("ON_MESSAGE", e)
@bot.event
async def on_member_remove(member):
    try:
        ch = bot.get_channel(WELCOME_CHANNEL_ID)
        if ch:
            await ch.send(f"👋 {member.display_name} keluar dari server. Bye bye!", delete_after=30)
    except:
        pass
class WelcomeView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Lihat Pricelist", style=discord.ButtonStyle.primary, emoji="🏷️", custom_id="welcome_pricelist")
    async def p(self, i, b):
        try:
            await i.response.send_message(view=make_pricelist_layout(), ephemeral=True)
        except:
            pass
    @discord.ui.button(label="Buka Tiket / Order", style=discord.ButtonStyle.success, emoji="🎫", custom_id="welcome_ticket")
    async def t(self, i, b):
        try:
            await i.response.send_modal(TicketFormModal())
        except Exception as e:
            log_error("WELCOME_TICKET", e)
    @discord.ui.button(label="Lihat Pembayaran", style=discord.ButtonStyle.secondary, emoji="💳", custom_id="welcome_pay")
    async def pay(self, i, b):
        try:
            await i.response.send_message(embed=make_pay_embed(), view=PayView(), ephemeral=True)
        except:
            pass
    @discord.ui.button(label="Cara Order", style=discord.ButtonStyle.secondary, emoji="🛒", custom_id="welcome_order")
    async def o(self, i, b):
        try:
            await i.response.send_message(embed=make_order_embed(), ephemeral=True)
        except:
            pass
    @discord.ui.button(label="Claim Daily", style=discord.ButtonStyle.success, emoji="📅", custom_id="welcome_daily")
    async def d(self, i, b):
        try:
            await do_daily_interaction(i)
        except Exception as e:
            log_error("WELCOME_DAILY", e)
async def do_daily_interaction(i):
    uid = i.user.id
    d = get_level_data(uid)
    if d.get("daily") == today():
        return await i.response.send_message("Daily udah di claim hari ini! Besok lagi ya!", ephemeral=True)
    d["daily"] = today()
    save_level_data(uid, d)
    add_coins(uid, CFG("daily_reward"))
    add_xp(uid, 20)
    await i.response.send_message(f"Daily claimed! +{CFG('daily_reward')} Coins +20 XP!", ephemeral=True)
class PayView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="QRIS", style=discord.ButtonStyle.primary, emoji="📱", custom_id="pay_qris")
    async def q(self, i, b):
        try:
            p = load_pay()
            e = discord.Embed(title=f"📱 QRIS - {CFG('shop_name')}", description=f"Scan QR di bawah ya!\n\nNama: {p['qris_name']}\nSupport: DANA, OVO, GOPAY, ShopeePay, Bank, dll!\n\nKirim bukti TF di tiket ya!", color=GREEN)
            if PAY("qris_url"):
                e.set_image(url=PAY("qris_url"))
            await i.response.send_message(embed=e, ephemeral=True)
        except:
            pass
    @discord.ui.button(label="DANA", style=discord.ButtonStyle.primary, emoji="💙", custom_id="pay_dana")
    async def d(self, i, b):
        try:
            await i.response.send_message(f"💙 DANA\nNomor: {PAY('dana')}\nNama: {PAY('dana_name')}", ephemeral=True)
        except:
            pass
    @discord.ui.button(label="OVO", style=discord.ButtonStyle.primary, emoji="💜", custom_id="pay_ovo")
    async def o(self, i, b):
        try:
            await i.response.send_message(f"💜 OVO\nNomor: {PAY('ovo')}\nNama: {PAY('ovo_name')}", ephemeral=True)
        except:
            pass
    @discord.ui.button(label="GOPAY", style=discord.ButtonStyle.success, emoji="💚", custom_id="pay_gopay")
    async def g(self, i, b):
        try:
            await i.response.send_message(f"💚 GOPAY\nNomor: {PAY('gopay')}\nNama: {PAY('gopay_name')}", ephemeral=True)
        except:
            pass
    @discord.ui.button(label="Transfer Bank", style=discord.ButtonStyle.secondary, emoji="🏦", custom_id="pay_bank")
    async def bank(self, i, b):
        try:
            await i.response.send_message(f"🏦 BANK\n{PAY('bank')}\n{PAY('bank2')}", ephemeral=True)
        except:
            pass
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.success, emoji="🎫", custom_id="pay_ticket")
    async def t(self, i, b):
        try:
            await i.response.send_modal(TicketFormModal())
        except:
            pass
    @discord.ui.button(label="Cek Promo", style=discord.ButtonStyle.secondary, emoji="🎉", custom_id="pay_promo")
    async def promo(self, i, b):
        try:
            await i.response.send_message(embed=make_promo_embed(), ephemeral=True)
        except:
            pass
class ReviewStarsView(discord.ui.View):
    def __init__(self, rep_num, produk, nominal):
        super().__init__(timeout=None)
        self.rep_num = rep_num
        self.produk = produk
        self.nominal = nominal
    @discord.ui.button(label="5 - Sempurna!", style=discord.ButtonStyle.success, emoji="⭐", custom_id="rev_5")
    async def s5(self, i, b):
        await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 5))
    @discord.ui.button(label="4 - Bagus", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="rev_4")
    async def s4(self, i, b):
        await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 4))
    @discord.ui.button(label="3 - Lumayan", style=discord.ButtonStyle.secondary, emoji="⭐", custom_id="rev_3")
    async def do3(self, i, b):
        await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 3))
    @discord.ui.button(label="1-2 - Kurang", style=discord.ButtonStyle.danger, emoji="⭐", custom_id="rev_low")
    async def slow(self, i, b):
        await i.response.send_modal(ReviewUlasanModal(self.rep_num, self.produk, self.nominal, 2))
class ReviewUlasanModal(discord.ui.Modal, title="Kasih Ulasan Yuk!"):
    def __init__(self, rep_num, produk, nominal, rating):
        super().__init__()
        self.rep_num = rep_num
        self.produk = produk
        self.nominal = nominal
        self.rating = rating
        self.ulasan = discord.ui.TextInput(label="Ulasan Kamu", placeholder="Contoh: Fast banget, admin ramah, recommended!", required=True, max_length=200)
        self.add_item(self.ulasan)
    async def on_submit(self, i):
        try:
            num = nxt(VOUCH_FILE)
            e = make_vouch_embed(num, i.user.mention, self.produk, self.rating, self.ulasan.value, CFG("shop_name"), f"MIPI-{self.rep_num}")
            ch = bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try:
                    ch = await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except:
                    ch = None
            if ch:
                await ch.send(embed=e)
            await i.response.send_message(f"Makasih udah kasih rating {self.rating} + ulasan! Vouch kamu udah ke-post! +50 Coins!", ephemeral=True)
            try:
                await i.user.send(f"Makasih udah belanja di {CFG('shop_name')}! Ditunggu order berikutnya ya!")
            except:
                pass
            add_coins(i.user.id, 50)
        except Exception as e:
            log_error("REVIEW_MODAL", e)
async def send_dm_review(user_id, rep_num, produk, nominal):
    try:
        if not CFG("dm_review_on"):
            return
        user = bot.get_user(user_id)
        if user is None:
            try:
                user = await bot.fetch_user(user_id)
            except:
                return
        e = discord.Embed(title="Pesanan Kamu Selesai! Kasih Rating Yuk!", description=f"Halo! Pesanan kamu {produk} (Rp {nominal}) udah selesai!\n\nBantu kami dengan kasih rating + ulasan ya! Cuma 5 detik kok!\n\nKlik bintang di bawah!", color=PINK)
        if CFG("banner"):
            e.set_image(url=CFG("banner"))
        await user.send(embed=e, view=ReviewStarsView(rep_num, produk, nominal))
    except Exception as e:
        log_error("DM_REVIEW", e)
class TicketFormModal(discord.ui.Modal, title="Formulir Pemesanan Tiket"):
    jenis = discord.ui.TextInput(label="Jenis Produk", placeholder="Contoh: Nitro Boost", required=True, max_length=100)
    jumlah = discord.ui.TextInput(label="Jumlah Produk", placeholder="1", default="1", required=True, max_length=10)
    catatan = discord.ui.TextInput(label="Catatan Tambahan", placeholder="Tuliskan catatan tambahan jika ada...", required=False, style=discord.TextStyle.paragraph, max_length=1000)
    async def on_submit(self, i):
        try:
            await create_ticket_new(i, self.jenis.value, self.jumlah.value, self.catatan.value)
        except Exception as e:
            log_error("TICKET_MODAL", e)
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket", style=discord.ButtonStyle.secondary, emoji="🎫", custom_id="ticket_open_new")
    async def open_ticket(self, i, b):
        try:
            await i.response.send_modal(TicketFormModal())
        except Exception as e:
            log_error("TICKET_OPEN", e)
class DoneModal(discord.ui.Modal, title="Pesanan Selesai - Reputation"):
    produk = discord.ui.TextInput(label="Produk", placeholder="Contoh: Payout (20Kx)", required=True, max_length=100)
    nominal = discord.ui.TextInput(label="Nominal", placeholder="Contoh: 2300000", required=True, max_length=50)
    link_foto = discord.ui.TextInput(label="Link Foto Bukti", placeholder="Paste link foto bukti disini", required=True, max_length=500)
    async def on_submit(self, i):
        try:
            data = ticket_data.get(i.channel.id)
            if not data:
                return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            raw = self.nominal.value.replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "").replace(" ", "").strip()
            try:
                nominal_str = f"{int(raw):,}".replace(",", ".")
            except:
                nominal_str = self.nominal.value
            data["rep_produk"] = self.produk.value
            data["rep_nominal"] = nominal_str
            data["rep_link_foto"] = self.link_foto.value.strip()
            await i.response.send_message(f"Produk: {self.produk.value}\nNominal: {nominal_str}\nLink Foto: Udah di isi!\n\nLangsung kirim reputation + DM review ke buyer ya...", ephemeral=False)
            await send_reputation_and_close(i.channel, i.user, [], link_foto=data["rep_link_foto"])
        except Exception as e:
            log_error("DONE_MODAL", e)
async def send_reputation_and_close(channel, closer, attachments, link_foto=""):
    try:
        data = ticket_data.get(channel.id)
        if not data:
            return
        rep_num = nxt(REP_FILE)
        tgl = datetime.now().strftime("%m/%d/%y")
        e = make_rep_embed(rep_num, f"<@{data['user']}>", data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"), tgl)
        if link_foto:
            e.set_image(url=link_foto)
        rep_ch = bot.get_channel(REPUTATION_CHANNEL_ID)
        if rep_ch is None:
            try:
                rep_ch = await bot.fetch_channel(REPUTATION_CHANNEL_ID)
            except:
                rep_ch = None
        if rep_ch:
            await rep_ch.send(embed=e)
        await send_dm_review(data['user'], rep_num, data.get("rep_produk", data['jenis']), data.get("rep_nominal", "0"))
        add_order(data['user'], data.get("rep_produk", data['jenis']), parse_rp(data.get("rep_nominal", "0")))
        d = get_level_data(data['user'])
        d["orders"] = d.get("orders", 0) + 1
        d["total_spent"] = d.get("total_spent", 0) + parse_rp(data.get("rep_nominal", "0"))
        save_level_data(data['user'], d)
        add_coins(data['user'], 100)
        now = datetime.now()
        dur = now - data["created"]
        jam = int(dur.total_seconds() // 3600)
        menit = int((dur.total_seconds() % 3600) // 60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try:
                log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except:
                log_ch = None
        if log_ch:
            le = discord.Embed(title=f"LOG TIKET - MIPI-{data['num']}", color=BLUE)
            le.add_field(name="Informasi Tiket", value=" ", inline=False)
            le.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False)
            le.add_field(name="Ditutup Oleh", value=f"{closer.mention}", inline=False)
            le.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False)
            le.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False)
            le.add_field(name="Durasi Layanan", value=f"{jam} Jam {menit} Menit", inline=False)
            le.add_field(name="Detail Pesanan", value=" ", inline=False)
            le.add_field(name="Produk", value=f"{data.get('rep_produk', data['jenis'])}", inline=False)
            le.add_field(name="Jumlah", value=f"{data['jumlah']}", inline=False)
            le.add_field(name="Total Transaksi", value=f"Rp {data.get('rep_nominal', '0')}", inline=False)
            le.add_field(name="Catatan", value=f"{data['catatan'] or '-'}", inline=False)
            await log_ch.send(embed=le)
        await channel.send(f"Reputation MIPI-{rep_num} berhasil di kirim!\nBot udah nge-DM buyer buat minta rating! +100 Coins!\nTiket ditutup, menghapus channel dalam 5 detik...")
        await asyncio.sleep(5)
        try:
            await channel.delete()
        except:
            pass
    except Exception as e:
        log_error("SEND_REP_CLOSE", e)
async def close_ticket_logic(i, data):
    try:
        try:
            if not i.response.is_done():
                await i.response.defer(ephemeral=True)
        except:
            pass
        now = datetime.now()
        dur = now - data["created"]
        jam = int(dur.total_seconds() // 3600)
        menit = int((dur.total_seconds() % 3600) // 60)
        log_ch = bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try:
                log_ch = await bot.fetch_channel(LOG_CHANNEL_ID)
            except:
                log_ch = None
        if log_ch:
            e = discord.Embed(title=f"LOG TIKET - MIPI-{data['num']}", color=BLUE)
            e.add_field(name="Informasi Tiket", value=" ", inline=False)
            e.add_field(name="Pelanggan", value=f"<@{data['user']}>", inline=False)
            e.add_field(name="Ditutup Oleh", value=f"{i.user.mention}", inline=False)
            e.add_field(name="Waktu Dibuat", value=data["created"].strftime("%B %d, %Y at %I:%M %p"), inline=False)
            e.add_field(name="Waktu Ditutup", value=now.strftime("%B %d, %Y at %I:%M %p"), inline=False)
            e.add_field(name="Durasi Layanan", value=f"{jam} Jam {menit} Menit", inline=False)
            e.add_field(name="Detail Pesanan", value=" ", inline=False)
            e.add_field(name="Produk", value=f"{data['jenis']}", inline=False)
            e.add_field(name="Jumlah", value=f"{data['jumlah']}", inline=False)
            e.add_field(name="Total Transaksi", value="Rp 0", inline=False)
            e.add_field(name="Catatan", value=f"{data['catatan'] or '-'}", inline=False)
            await log_ch.send(embed=e)
        await i.channel.send("Tiket ditutup, menghapus channel dalam 5 detik...")
        await asyncio.sleep(5)
        try:
            await i.channel.delete()
        except:
            pass
    except Exception as e:
        log_error("CLOSE_TICKET", e)
class TicketControlView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket", style=discord.ButtonStyle.secondary, emoji="🔒", custom_id="ticket_close_new")
    async def close_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data:
                return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            await i.response.defer(ephemeral=True)
            await close_ticket_logic(i, data)
        except Exception as e:
            log_error("TICKET_CLOSE", e)
    @discord.ui.button(label="Klaim Tiket", style=discord.ButtonStyle.primary, emoji="🛡️", custom_id="ticket_claim_new")
    async def claim_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data:
                return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_ctx(i):
                return await i.response.send_message("Admin only!", ephemeral=True)
            if data.get("claimed_by"):
                return await i.response.send_message(f"Udah di klaim sama <@{data['claimed_by']}>!", ephemeral=True)
            data["claimed_by"] = i.user.id
            b.label = f"Diklaim: {i.user.display_name}"
            b.disabled = True
            await i.response.send_message(f"Ticket di klaim oleh {i.user.mention}!", ephemeral=False)
            try:
                await i.message.edit(view=self)
            except:
                pass
        except Exception as e:
            log_error("CLAIM", e)
    @discord.ui.button(label="Done", style=discord.ButtonStyle.success, emoji="✅", custom_id="ticket_done_new")
    async def done_ticket(self, i, b):
        try:
            data = ticket_data.get(i.channel.id)
            if not data:
                return await i.response.send_message("Data ticket gak ketemu!", ephemeral=True)
            if not is_admin_ctx(i):
                return await i.response.send_message("Admin only!", ephemeral=True)
            await i.response.send_modal(DoneModal())
        except Exception as e:
            log_error("DONE_BTN", e)
    @discord.ui.button(label="Kirim Payment", style=discord.ButtonStyle.primary, emoji="💳", custom_id="ticket_pay")
    async def pay_btn(self, i, b):
        try:
            await i.response.send_message(embed=make_pay_embed(), view=PayView(), ephemeral=False)
        except Exception as e:
            log_error("TICKET_PAY", e)
    @discord.ui.button(label="Cek Stock", style=discord.ButtonStyle.secondary, emoji="📦", custom_id="ticket_stock")
    async def stock_btn(self, i, b):
        try:
            await i.response.send_message(embed=make_stock_embed(), ephemeral=True)
        except:
            pass
async def create_ticket_new(i, jenis, jumlah, catatan):
    try:
        if is_blacklisted(i.user.id):
            return await i.response.send_message("Kamu di blacklist!", ephemeral=True)
        await i.response.defer(ephemeral=True)
        g = i.guild
        cat = discord.utils.get(g.categories, name=CFG("ticket_category"))
        if not cat:
            cat = await g.create_category(CFG("ticket_category"))
        num = nxt(TICKET_FILE)
        ch = await g.create_text_channel(f"ticket-{num}", category=cat)
        await ch.set_permissions(g.default_role, view_channel=False)
        await ch.set_permissions(i.user, view_channel=True, send_messages=True, read_message_history=True)
        ticket_data[ch.id] = {"num": num, "user": i.user.id, "jenis": jenis, "jumlah": jumlah, "catatan": catatan, "created": datetime.now(), "claimed_by": None}
        e = discord.Embed(title=f"{E('ticket')} Tiket MIPI-{num} - {CFG('shop_name')}", description=f"Halo {i.user.mention}, staff kami akan segera melayani pesanan Anda.\n\nJenis Produk: {jenis}\nJumlah Produk: {jumlah}\nCatatan Tambahan:\n{catatan if catatan else '-'}", color=PINK)
        if CFG("banner"):
            e.set_image(url=CFG("banner"))
        e.set_footer(text=f"Tiket ID: MIPI-{num} | Pembuat: {i.user.name}")
        e.timestamp = datetime.now()
        await ch.send(content=f"{i.user.mention} membuka tiket!", embed=e, view=TicketControlView())
        await i.followup.send(f"Tiket kamu dibuat! {ch.mention}", ephemeral=True)
    except Exception as e:
        log_error("CREATE_TICKET", e)
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d = load_pl()
        opts = [discord.SelectOption(label=v.get("title", k.upper())[:100], value=k, description="Klik buat liat harga") for k, v in d.items()]
        super().__init__(placeholder="Pilih Kategori Produk (Robux / Akun)", options=opts, custom_id="pl_select_v2")
    async def callback(self, i):
        try:
            d = load_pl()[self.values[0]]
            e = discord.Embed(title=f"{d.get('emoji', '📁')} {d.get('title', '')} - {CFG('shop_name')}", description=f"{d.get('items', '')}\n\nHarga sewaktu-waktu dapat berubah mengikuti rate pasar.\nFast dan Aman - {CFG('shop_name')}", color=DARK)
            if CFG("banner"):
                e.set_image(url=CFG("banner"))
            await i.response.send_message(embed=e, ephemeral=True)
        except Exception as e:
            log_error("PL_SELECT", e)
def make_pricelist_layout():
    text = f"DAFTAR HARGA ROBUX - {CFG('shop_name')}\nSilakan pilih kategori produk pada menu dropdown di bawah:\nHarga sewaktu-waktu dapat berubah mengikuti rate pasar. Rincian harga akan muncul secara privat."
    layout = discord.ui.LayoutView()
    try:
        container = discord.ui.Container(accent_color=DARK, spacing=discord.Spacing.small)
    except:
        container = discord.ui.Container(accent_color=DARK)
    container.add_item(discord.ui.TextDisplay(text))
    if CFG("banner"):
        container.add_item(discord.ui.MediaGallery(discord.MediaGalleryItem(media=CFG("banner"))))
    container.add_item(discord.ui.ActionRow(PricelistSelect()))
    layout.add_item(container)
    return layout
def make_pricelist_fallback():
    e = discord.Embed(title=f"DAFTAR HARGA ROBUX - {CFG('shop_name')}", description="Silakan pilih kategori produk pada menu dropdown di bawah:\nHarga sewaktu-waktu dapat berubah mengikuti rate pasar.", color=DARK)
    if CFG("banner"):
        e.set_image(url=CFG("banner"))
    return e
class PricelistFallbackView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PricelistSelect())
class GiveawayView(discord.ui.View):
    def __init__(self, gid):
        super().__init__(timeout=None)
        self.gid = gid
    @discord.ui.button(label="Ikut Giveaway", style=discord.ButtonStyle.success, emoji="🎁", custom_id="give_join")
    async def join(self, i, b):
        try:
            d = jload(GIVE_FILE, {})
            g = d.get(str(self.gid))
            if not g:
                return await i.response.send_message("Giveaway gak ketemu!", ephemeral=True)
            if i.user.id in g["joined"]:
                return await i.response.send_message("Udah join!", ephemeral=True)
            g["joined"].append(i.user.id)
            d[str(self.gid)] = g
            jsave(GIVE_FILE, d)
            await i.response.send_message(f"Kamu join giveaway {g['prize']}! Total: {len(g['joined'])} orang!", ephemeral=True)
        except Exception as e:
            log_error("GIVE_JOIN", e)
class GiveawayModal(discord.ui.Modal, title="Buat Giveaway"):
    prize = discord.ui.TextInput(label="Hadiah", placeholder="Contoh: 100 Robux", required=True)
    menit = discord.ui.TextInput(label="Durasi Menit", placeholder="Contoh: 60", default="60", required=True)
    async def on_submit(self, i):
        try:
            gid = nxt(GIVE_FILE)
            d = jload(GIVE_FILE, {})
            d[str(gid)] = {"prize": self.prize.value, "host": str(i.user.id), "joined": [], "time": now_str(), "menit": int(self.menit.value)}
            jsave(GIVE_FILE, d)
            await i.response.send_message(f"Giveaway dibuat! ID: {gid}", ephemeral=True)
            await i.channel.send(embed=discord.Embed(title=f"GIVEAWAY - {self.prize.value}", description=f"Host: {i.user.mention}\nDurasi: {self.menit.value} menit\n\nKlik tombol di bawah buat ikut!", color=GOLD), view=GiveawayView(gid))
            async def auto_end():
                await asyncio.sleep(int(self.menit.value) * 60)
                dd = jload(GIVE_FILE, {})
                gg = dd.get(str(gid))
                if gg and gg["joined"]:
                    win = random.choice(gg["joined"])
                    await i.channel.send(f"🎉 Giveaway {gg['prize']} selesai! Pemenang: <@{win}>! Hubungi admin buat klaim!")
            asyncio.create_task(auto_end())
        except Exception as e:
            log_error("GIVE_MODAL", e)
def make_mega_panel_embed():
    c = load_cfg()
    p = load_pay()
    return discord.Embed(title=f"PANEL PENGATURAN MEGA - {c['shop_name']}", description=f"Halo Raf!\nSemua pengaturan ada di sini! Tinggal klik!\n\nSTATUS:\nBanner: ON | Welcome: {'ON' if c['welcome_on'] else 'OFF'}\nDM Promo: {'ON' if c['dm_promo_on'] else 'OFF'} | DM Review: {'ON' if c['dm_review_on'] else 'OFF'}\nToko: {c['shop_name']} | DANA: {p['dana']}\n\nPilih yang mau diatur:", color=PINK)
class MegaPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Edit Harga", style=discord.ButtonStyle.primary, emoji="✏️", custom_id="mega_edit_harga")
    async def b1(self, i, b):
        try:
            await i.response.send_modal(EditHargaModal())
        except Exception as e:
            log_error("MEGA1", e)
    @discord.ui.button(label="Tambah Jualan", style=discord.ButtonStyle.success, emoji="➕", custom_id="mega_tambah")
    async def b2(self, i, b):
        try:
            await i.response.send_modal(TambahJualanModal())
        except Exception as e:
            log_error("MEGA2", e)
    @discord.ui.button(label="Tambah Kategori", style=discord.ButtonStyle.primary, emoji="📁", custom_id="mega_kategori")
    async def b3(self, i, b):
        try:
            await i.response.send_modal(TambahKategoriModal())
        except Exception as e:
            log_error("MEGA3", e)
    @discord.ui.button(label="Hapus Kategori", style=discord.ButtonStyle.danger, emoji="🗑️", custom_id="mega_hapus_kat")
    async def b4(self, i, b):
        try:
            await i.response.send_modal(HapusKategoriModal())
        except Exception as e:
            log_error("MEGA4", e)
    @discord.ui.button(label="Reset Pricelist", style=discord.ButtonStyle.danger, emoji="🔄", custom_id="mega_reset_pl")
    async def b5(self, i, b):
        try:
            json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
            await i.response.send_message("Pricelist di reset!", ephemeral=True)
        except Exception as e:
            log_error("MEGA5", e)
    @discord.ui.button(label="Ganti Banner", style=discord.ButtonStyle.secondary, emoji="🖼️", custom_id="mega_banner")
    async def b6(self, i, b):
        try:
            await i.response.send_modal(GantiBannerModal())
        except Exception as e:
            log_error("MEGA6", e)
    @discord.ui.button(label="Ganti Nama Toko", style=discord.ButtonStyle.secondary, emoji="🏪", custom_id="mega_nama")
    async def b7(self, i, b):
        try:
            await i.response.send_modal(GantiNamaTokoModal())
        except Exception as e:
            log_error("MEGA7", e)
    @discord.ui.button(label="Ganti Emoji Sistem", style=discord.ButtonStyle.secondary, emoji="😍", custom_id="mega_emoji_sys")
    async def b8(self, i, b):
        try:
            await i.response.send_modal(GantiEmojiSistemModal("ticket", "Ticket"))
        except Exception as e:
            log_error("MEGA8", e)
    @discord.ui.button(label="Ganti Emoji Kategori", style=discord.ButtonStyle.secondary, emoji="😍", custom_id="mega_emoji_kat")
    async def b9(self, i, b):
        try:
            await i.response.send_modal(GantiEmojiKategoriModal())
        except Exception as e:
            log_error("MEGA9", e)
    @discord.ui.button(label="Lihat Semua Emoji", style=discord.ButtonStyle.secondary, emoji="👀", custom_id="mega_lihat_emoji")
    async def b10(self, i, b):
        try:
            d = load_emoji()
            txt = "\n".join([f"{v} = {k}" for k, v in d.items()])
            await i.response.send_message(embed=discord.Embed(title="Semua Emoji", description=txt, color=PINK), ephemeral=True)
        except Exception as e:
            log_error("MEGA10", e)
    @discord.ui.button(label="Toggle Welcome", style=discord.ButtonStyle.primary, emoji="👋", custom_id="mega_welcome")
    async def b11(self, i, b):
        try:
            c = load_cfg()
            c["welcome_on"] = not c["welcome_on"]
            save_cfg(c)
            await i.response.send_message(f"Welcome: {'ON' if c['welcome_on'] else 'OFF'}", ephemeral=True)
        except Exception as e:
            log_error("MEGA11", e)
    @discord.ui.button(label="Toggle DM Promo", style=discord.ButtonStyle.primary, emoji="📩", custom_id="mega_dm_promo")
    async def b12(self, i, b):
        try:
            c = load_cfg()
            c["dm_promo_on"] = not c["dm_promo_on"]
            save_cfg(c)
            await i.response.send_message(f"DM Promo: {'ON' if c['dm_promo_on'] else 'OFF'}", ephemeral=True)
        except Exception as e:
            log_error("MEGA12", e)
    @discord.ui.button(label="Toggle DM Review", style=discord.ButtonStyle.primary, emoji="⭐", custom_id="mega_dm_review")
    async def b13(self, i, b):
        try:
            c = load_cfg()
            c["dm_review_on"] = not c["dm_review_on"]
            save_cfg(c)
            await i.response.send_message(f"DM Review: {'ON' if c['dm_review_on'] else 'OFF'}", ephemeral=True)
        except Exception as e:
            log_error("MEGA13", e)
    @discord.ui.button(label="Kirim Pricelist", style=discord.ButtonStyle.success, emoji="🏷️", custom_id="mega_kirim_pl")
    async def b14(self, i, b):
        try:
            await i.response.send_message("Pricelist dikirim!", ephemeral=True)
            await i.channel.send(view=make_pricelist_layout())
        except Exception as e:
            log_error("MEGA14", e)
    @discord.ui.button(label="Kirim Ticket Panel", style=discord.ButtonStyle.success, emoji="🎫", custom_id="mega_kirim_ticket")
    async def b15(self, i, b):
        try:
            await i.response.send_message("Ticket panel dikirim!", ephemeral=True)
            await i.channel.send(embed=make_ticket_panel(), view=TicketView())
        except Exception as e:
            log_error("MEGA15", e)
    @discord.ui.button(label="Kirim Welcome Test", style=discord.ButtonStyle.success, emoji="👋", custom_id="mega_welcome_test")
    async def b16(self, i, b):
        try:
            await i.response.send_message("Welcome test dikirim!", ephemeral=True)
            await i.channel.send(embed=make_welcome_embed(i.user), view=WelcomeView())
        except Exception as e:
            log_error("MEGA16", e)
    @discord.ui.button(label="Kirim Top Sultan", style=discord.ButtonStyle.secondary, emoji="👑", custom_id="mega_topsultan")
    async def b17(self, i, b):
        try:
            await i.response.send_message("Top Sultan dikirim!", ephemeral=True)
            await i.channel.send(embed=make_topsultan_embed())
        except Exception as e:
            log_error("MEGA17", e)
    @discord.ui.button(label="Test DM Review", style=discord.ButtonStyle.secondary, emoji="⭐", custom_id="mega_test_dm")
    async def b19(self, i, b):
        try:
            await send_dm_review(i.user.id, 999, "Test Produk", "100000")
            await i.response.send_message("DM Review test dikirim ke DM lu!", ephemeral=True)
        except Exception as e:
            log_error("MEGA19", e)
    @discord.ui.button(label="Lihat Statistik", style=discord.ButtonStyle.primary, emoji="📊", custom_id="mega_stat")
    async def b20(self, i, b):
        try:
            await i.response.send_message(f"Statistik {CFG('shop_name')}\nTotal Tiket: {cnt(TICKET_FILE)}\nTotal Vouch: {cnt(VOUCH_FILE)}\nTotal Reputation: {cnt(REP_FILE)}\nMember: {i.guild.member_count}", ephemeral=True)
        except Exception as e:
            log_error("MEGA20", e)
    @discord.ui.button(label="Ganti Teks Welcome", style=discord.ButtonStyle.secondary, emoji="✏️", custom_id="mega_welcome_text")
    async def b21(self, i, b):
        try:
            await i.response.send_modal(GantiWelcomeModal())
        except Exception as e:
            log_error("MEGA21", e)
    @discord.ui.button(label="Ganti Teks Promo", style=discord.ButtonStyle.secondary, emoji="✏️", custom_id="mega_promo_text")
    async def b22(self, i, b):
        try:
            await i.response.send_modal(GantiPromoModal())
        except Exception as e:
            log_error("MEGA22", e)
    @discord.ui.button(label="Reset Config", style=discord.ButtonStyle.danger, emoji="⚠️", custom_id="mega_reset_cfg")
    async def b23(self, i, b):
        try:
            json.dump(CFG_DEFAULT, open(CFG_FILE, "w"), indent=2)
            await i.response.send_message("Config di reset!", ephemeral=True)
        except Exception as e:
            log_error("MEGA23", e)
    @discord.ui.button(label="Ganti DANA", style=discord.ButtonStyle.primary, emoji="💙", custom_id="mega_dana")
    async def b24(self, i, b):
        try:
            await i.response.send_modal(GantiPayModal("dana", "DANA"))
        except Exception as e:
            log_error("MEGA24", e)
    @discord.ui.button(label="Ganti OVO", style=discord.ButtonStyle.primary, emoji="💜", custom_id="mega_ovo")
    async def b25(self, i, b):
        try:
            await i.response.send_modal(GantiPayModal("ovo", "OVO"))
        except Exception as e:
            log_error("MEGA25", e)
    @discord.ui.button(label="Ganti GOPAY", style=discord.ButtonStyle.success, emoji="💚", custom_id="mega_gopay")
    async def b26(self, i, b):
        try:
            await i.response.send_modal(GantiPayModal("gopay", "GOPAY"))
        except Exception as e:
            log_error("MEGA26", e)
    @discord.ui.button(label="Ganti QRIS", style=discord.ButtonStyle.success, emoji="📱", custom_id="mega_qris")
    async def b27(self, i, b):
        try:
            await i.response.send_modal(GantiPayModal("qris_url", "QRIS Link Gambar"))
        except Exception as e:
            log_error("MEGA27", e)
    @discord.ui.button(label="Ganti Bank", style=discord.ButtonStyle.secondary, emoji="🏦", custom_id="mega_bank")
    async def b28(self, i, b):
        try:
            await i.response.send_modal(GantiPayModal("bank", "Bank"))
        except Exception as e:
            log_error("MEGA28", e)
    @discord.ui.button(label="Kirim Pay Panel", style=discord.ButtonStyle.success, emoji="💳", custom_id="mega_kirim_pay")
    async def b29(self, i, b):
        try:
            await i.response.send_message("Pay panel dikirim!", ephemeral=True)
            await i.channel.send(embed=make_pay_embed(), view=PayView())
        except Exception as e:
            log_error("MEGA29", e)
    @discord.ui.button(label="Kirim Cara Order", style=discord.ButtonStyle.success, emoji="🛒", custom_id="mega_kirim_order")
    async def b30(self, i, b):
        try:
            await i.response.send_message("Cara order dikirim!", ephemeral=True)
            await i.channel.send(embed=make_order_embed(), view=WelcomeView())
        except Exception as e:
            log_error("MEGA30", e)
    @discord.ui.button(label="Tambah Stock", style=discord.ButtonStyle.primary, emoji="📦", custom_id="mega_addstock")
    async def b31(self, i, b):
        try:
            await i.response.send_modal(AddStockModal())
        except Exception as e:
            log_error("MEGA31", e)
    @discord.ui.button(label="Tambah Promo", style=discord.ButtonStyle.success, emoji="🎉", custom_id="mega_addpromo")
    async def b32(self, i, b):
        try:
            await i.response.send_modal(AddPromoModal())
        except Exception as e:
            log_error("MEGA32", e)
    @discord.ui.button(label="Buat Giveaway", style=discord.ButtonStyle.success, emoji="🎁", custom_id="mega_give")
    async def b33(self, i, b):
        try:
            await i.response.send_modal(GiveawayModal())
        except Exception as e:
            log_error("MEGA33", e)
    @discord.ui.button(label="Maintenance ON/OFF", style=discord.ButtonStyle.danger, emoji="🛠️", custom_id="mega_maint")
    async def b34(self, i, b):
        try:
            c = load_cfg()
            c["maintenance"] = not c.get("maintenance", False)
            save_cfg(c)
            await i.response.send_message(f"Maintenance: {'ON' if c['maintenance'] else 'OFF'}", ephemeral=True)
        except Exception as e:
            log_error("MEGA34", e)
    @discord.ui.button(label="Broadcast Promo", style=discord.ButtonStyle.primary, emoji="📢", custom_id="mega_broadcast")
    async def b35(self, i, b):
        try:
            await i.response.send_modal(BroadcastModal())
        except Exception as e:
            log_error("MEGA35", e)
    @discord.ui.button(label="Blacklist User", style=discord.ButtonStyle.danger, emoji="🚫", custom_id="mega_blacklist")
    async def b36(self, i, b):
        try:
            await i.response.send_modal(BlacklistModal())
        except Exception as e:
            log_error("MEGA36", e)
    @discord.ui.button(label="Warn User", style=discord.ButtonStyle.danger, emoji="⚠️", custom_id="mega_warn")
    async def b37(self, i, b):
        try:
            await i.response.send_modal(WarnModal())
        except Exception as e:
            log_error("MEGA37", e)
    @discord.ui.button(label="Kasih Coins", style=discord.ButtonStyle.success, emoji="🪙", custom_id="mega_coins")
    async def b38(self, i, b):
        try:
            await i.response.send_modal(GiveCoinsModal())
        except Exception as e:
            log_error("MEGA38", e)
    @discord.ui.button(label="Kirim Rules", style=discord.ButtonStyle.secondary, emoji="📜", custom_id="mega_rules")
    async def b39(self, i, b):
        try:
            await i.response.send_message("Rules dikirim!", ephemeral=True)
            await i.channel.send(embed=discord.Embed(title="PERATURAN - MIPI STORE", description="1. Dilarang menipu\n2. Dilarang spam\n3. Hormati admin\n4. Jangan TF sebelum admin konfirmasi", color=RED))
        except Exception as e:
            log_error("MEGA39", e)
    @discord.ui.button(label="Info Bot", style=discord.ButtonStyle.secondary, emoji="🤖", custom_id="mega_info")
    async def b40(self, i, b):
        try:
            await i.response.send_message(f"MIPI STORE Bot\nServer: {i.guild.name}\nMember: {i.guild.member_count}\nPing: {round(bot.latency*1000)}ms", ephemeral=True)
        except Exception as e:
            log_error("MEGA40", e)
class EditHargaModal(discord.ui.Modal, title="Edit Harga"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / payout / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Item", placeholder="Contoh: 100 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga Baru", placeholder="Contoh: Rp 14.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl()
            k = self.kategori.value.lower()
            if k in d:
                d[k]["items"] = "\n".join([f"{self.nama.value} - {self.harga.value}" if self.nama.value.lower() in l.lower() else l for l in d[k].get("items", "").split("\n")])
                save_pl(d)
                await i.response.send_message(f"{self.nama.value} di {k} jadi {self.harga.value}!", ephemeral=True)
            else:
                await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e:
            log_error("EDIT_HARGA", e)
class TambahJualanModal(discord.ui.Modal, title="Tambah Jualan"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    nama = discord.ui.TextInput(label="Nama Barang", placeholder="Contoh: 2000 Robux", required=True)
    harga = discord.ui.TextInput(label="Harga", placeholder="Contoh: Rp 260.000", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl()
            k = self.kategori.value.lower()
            if k in d:
                d[k]["items"] = d[k].get("items", "") + f"\n{self.nama.value} - {self.harga.value}"
                save_pl(d)
                await i.response.send_message(f"Tambah {self.nama.value} - {self.harga.value} ke {k}!", ephemeral=True)
        except Exception as e:
            log_error("TAMBAH", e)
class TambahKategoriModal(discord.ui.Modal, title="Tambah Kategori Baru"):
    nama = discord.ui.TextInput(label="Nama Kategori (huruf kecil, tanpa spasi)", placeholder="Contoh: akun", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro", placeholder="Paste emoji disini", required=True)
    judul = discord.ui.TextInput(label="Judul Tampil", placeholder="Contoh: AKUN ROBLOX", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl()
            k = self.nama.value.lower().replace(" ", "_")
            d[k] = {"title": self.judul.value, "emoji": self.emoji.value, "items": "Barang baru - Rp 0"}
            save_pl(d)
            await i.response.send_message(f"Kategori {self.judul.value} berhasil dibuat!", ephemeral=True)
        except Exception as e:
            log_error("TAMBAH_KAT", e)
class HapusKategoriModal(discord.ui.Modal, title="Hapus Kategori"):
    kategori = discord.ui.TextInput(label="Kategori yang mau dihapus", placeholder="Contoh: vilog", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl()
            k = self.kategori.value.lower()
            if k in d:
                del d[k]
                save_pl(d)
                await i.response.send_message(f"Kategori {k} dihapus!", ephemeral=True)
            else:
                await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e:
            log_error("HAPUS_KAT", e)
class GantiBannerModal(discord.ui.Modal, title="Ganti Banner"):
    link = discord.ui.TextInput(label="Link Banner Baru", placeholder="Paste link gambar disini", required=True, max_length=500)
    async def on_submit(self, i):
        try:
            c = load_cfg()
            c["banner"] = self.link.value.strip()
            save_cfg(c)
            await i.response.send_message("Banner diganti!", ephemeral=True)
        except Exception as e:
            log_error("BANNER", e)
class GantiNamaTokoModal(discord.ui.Modal, title="Ganti Nama Toko"):
    nama = discord.ui.TextInput(label="Nama Toko Baru", placeholder="Contoh: MIPI STORE", required=True)
    async def on_submit(self, i):
        try:
            c = load_cfg()
            c["shop_name"] = self.nama.value.strip()
            save_cfg(c)
            await i.response.send_message(f"Nama toko jadi {self.nama.value}!", ephemeral=True)
        except Exception as e:
            log_error("NAMA_TOKO", e)
class GantiWelcomeModal(discord.ui.Modal, title="Ganti Teks Welcome"):
    teks = discord.ui.TextInput(label="Teks Welcome Baru", placeholder="Contoh: Selamat Datang di MIPI STORE!", required=True)
    async def on_submit(self, i):
        try:
            c = load_cfg()
            c["welcome_text"] = self.teks.value
            save_cfg(c)
            await i.response.send_message("Teks welcome diganti!", ephemeral=True)
        except Exception as e:
            log_error("WELCOME_TXT", e)
class GantiPromoModal(discord.ui.Modal, title="Ganti Teks Promo DM"):
    teks = discord.ui.TextInput(label="Teks Promo Baru", placeholder="Contoh: Lagi cari Robux murah?", required=True, style=discord.TextStyle.paragraph)
    async def on_submit(self, i):
        try:
            c = load_cfg()
            c["promo_text"] = self.teks.value
            save_cfg(c)
            await i.response.send_message("Teks promo diganti!", ephemeral=True)
        except Exception as e:
            log_error("PROMO_TXT", e)
class GantiEmojiSistemModal(discord.ui.Modal, title="Ganti Emoji Sistem"):
    def __init__(self, key: str, label: str):
        super().__init__()
        self.key = key
        self.emoji_input = discord.ui.TextInput(label=f"Emoji Baru Buat {label}", placeholder="Paste emoji disini", required=True)
        self.add_item(self.emoji_input)
    async def on_submit(self, i):
        try:
            d = load_emoji()
            d[self.key] = self.emoji_input.value.strip()
            save_emoji(d)
            await i.response.send_message(f"Emoji {self.key} diganti!", ephemeral=True)
        except Exception as e:
            log_error("EMOJI_SYS", e)
class GantiEmojiKategoriModal(discord.ui.Modal, title="Ganti Emoji Kategori"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    emoji = discord.ui.TextInput(label="Emoji Nitro Baru", placeholder="Paste emoji disini", required=True)
    async def on_submit(self, i):
        try:
            d = load_pl()
            k = self.kategori.value.lower()
            if k in d:
                d[k]["emoji"] = self.emoji.value
                save_pl(d)
                await i.response.send_message(f"Emoji {k} diganti!", ephemeral=True)
            else:
                await i.response.send_message("Kategori gak ketemu!", ephemeral=True)
        except Exception as e:
            log_error("EMOJI_KAT", e)
class GantiPayModal(discord.ui.Modal, title="Ganti Pembayaran"):
    def __init__(self, key: str, label: str):
        super().__init__()
        self.key = key
        self.val = discord.ui.TextInput(label=f"{label} Baru", placeholder="Isi nomor / link baru", required=True, max_length=500)
        self.add_item(self.val)
    async def on_submit(self, i):
        try:
            d = load_pay()
            d[self.key] = self.val.value.strip()
            save_pay(d)
            await i.response.send_message(f"{self.key} diganti jadi {self.val.value}!", ephemeral=True)
        except Exception as e:
            log_error("PAY_MODAL", e)
class AddStockModal(discord.ui.Modal, title="Tambah Stock"):
    kategori = discord.ui.TextInput(label="Kategori", placeholder="vilog / send / dll", required=True)
    jumlah = discord.ui.TextInput(label="Jumlah Stock", placeholder="Contoh: 1000", required=True)
    async def on_submit(self, i):
        try:
            n = int(self.jumlah.value)
            total = add_stock(self.kategori.value.lower(), n)
            await i.response.send_message(f"Stock {self.kategori.value} sekarang {total}!", ephemeral=True)
        except Exception as e:
            log_error("ADDSTOCK", e)
class AddPromoModal(discord.ui.Modal, title="Tambah Promo"):
    code = discord.ui.TextInput(label="Kode Promo", placeholder="Contoh: GACOR20", required=True)
    disc = discord.ui.TextInput(label="Diskon persen", placeholder="Contoh: 20", required=True)
    desc = discord.ui.TextInput(label="Deskripsi", placeholder="Diskon 20 persen All Item", required=True)
    async def on_submit(self, i):
        try:
            d = load_promo()
            d.append({"code": self.code.value.upper(), "disc": int(self.disc.value), "desc": self.desc.value, "active": True})
            save_promo(d)
            await i.response.send_message(f"Promo {self.code.value} dibuat!", ephemeral=True)
        except Exception as e:
            log_error("ADDPROMO", e)
class BroadcastModal(discord.ui.Modal, title="Broadcast"):
    pesan = discord.ui.TextInput(label="Pesan Broadcast", placeholder="Contoh: Promo hari ini!", required=True, style=discord.TextStyle.paragraph)
    async def on_submit(self, i):
        try:
            await i.response.send_message("Broadcast dikirim ke channel ini!", ephemeral=True)
            await i.channel.send(embed=discord.Embed(title=f"PENGUMUMAN - {CFG('shop_name')}", description=self.pesan.value, color=GOLD))
        except Exception as e:
            log_error("BROADCAST", e)
class BlacklistModal(discord.ui.Modal, title="Blacklist User"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    alasan = discord.ui.TextInput(label="Alasan", placeholder="Penipu", required=True)
    async def on_submit(self, i):
        try:
            add_blacklist(self.uid.value)
            await i.response.send_message(f"<@{self.uid.value}> di blacklist! Alasan: {self.alasan.value}", ephemeral=True)
        except Exception as e:
            log_error("BLACKLIST", e)
class WarnModal(discord.ui.Modal, title="Warn User"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    alasan = discord.ui.TextInput(label="Alasan Warn", placeholder="Spam", required=True)
    async def on_submit(self, i):
        try:
            n = add_warn(self.uid.value, self.alasan.value, str(i.user.id))
            await i.response.send_message(f"<@{self.uid.value}> di warn! Total warn: {n}", ephemeral=True)
        except Exception as e:
            log_error("WARN_MODAL", e)
class GiveCoinsModal(discord.ui.Modal, title="Kasih Coins"):
    uid = discord.ui.TextInput(label="ID User", placeholder="123456789012345678", required=True)
    jumlah = discord.ui.TextInput(label="Jumlah Coins", placeholder="100", required=True)
    async def on_submit(self, i):
        try:
            total = add_coins(int(self.uid.value), int(self.jumlah.value))
            await i.response.send_message(f"Coins <@{self.uid.value}> sekarang {total}!", ephemeral=True)
        except Exception as e:
            log_error("GIVECOINS", e)
class AfkModal(discord.ui.Modal, title="Set AFK"):
    alasan = discord.ui.TextInput(label="Alasan AFK", placeholder="Lagi makan", required=True)
    async def on_submit(self, i):
        try:
            set_afk(i.user.id, self.alasan.value)
            await i.response.send_message(f"AFK di set: {self.alasan.value}", ephemeral=True)
        except Exception as e:
            log_error("AFK", e)
@bot.command(name="panel")
async def panel_prefix(ctx):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!", delete_after=5)
        await ctx.send(embed=make_mega_panel_embed(), view=MegaPanelView())
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("PANEL_PREFIX", e)
@bot.command(name="pay")
async def pay_prefix(ctx):
    try:
        await ctx.send(embed=make_pay_embed(), view=PayView())
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("PAY_PREFIX", e)
@bot.command(name="dana")
async def dana_prefix(ctx):
    try:
        await ctx.send(f"DANA - {CFG('shop_name')}\nNomor: {PAY('dana')}\nNama: {PAY('dana_name')}")
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("DANA", e)
@bot.command(name="ovo")
async def ovo_prefix(ctx):
    try:
        await ctx.send(f"OVO - {CFG('shop_name')}\nNomor: {PAY('ovo')}\nNama: {PAY('ovo_name')}")
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("OVO", e)
@bot.command(name="gopay")
async def gopay_prefix(ctx):
    try:
        await ctx.send(f"GOPAY - {CFG('shop_name')}\nNomor: {PAY('gopay')}\nNama: {PAY('gopay_name')}")
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("GOPAY", e)
@bot.command(name="bank")
async def bank_prefix(ctx):
    try:
        await ctx.send(f"TRANSFER BANK - {CFG('shop_name')}\n{PAY('bank')}\n{PAY('bank2')}")
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("BANK", e)
@bot.command(name="order")
async def order_prefix(ctx):
    try:
        await ctx.send(embed=make_order_embed(), view=WelcomeView())
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("ORDER", e)
@bot.command(name="help")
async def help_prefix(ctx):
    try:
        await ctx.send(embed=make_help_embed())
    except Exception as e:
        log_error("HELP", e)
@bot.command(name="pricelist")
async def pricelist_prefix(ctx):
    try:
        await ctx.send(view=make_pricelist_layout())
    except:
        await ctx.send(embed=make_pricelist_fallback(), view=PricelistFallbackView())
    await safe_delete(ctx.message)
@bot.command(name="ticket")
async def ticket_prefix(ctx):
    try:
        await ctx.send(embed=make_ticket_panel(), view=TicketView())
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("TICKET_PREFIX", e)
@bot.command(name="topsultan")
async def topsultan_prefix(ctx):
    try:
        await ctx.send(embed=make_topsultan_embed())
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("TOPSULTAN", e)
@bot.command(name="ping")
async def ping_prefix(ctx):
    try:
        await ctx.send(f"Pong! Bot nyala | Server: {ctx.guild.name} | Member: {ctx.guild.member_count} | Ping: {round(bot.latency*1000)}ms")
    except Exception as e:
        log_error("PING", e)
@bot.command(name="info")
async def info_prefix(ctx):
    try:
        await ctx.send(embed=make_info_embed(ctx.guild))
    except Exception as e:
        log_error("INFO", e)
@bot.command(name="profile")
async def profile_prefix(ctx, user: discord.Member = None):
    try:
        u = user or ctx.author
        await ctx.send(embed=make_profile_embed(u))
    except Exception as e:
        log_error("PROFILE", e)
@bot.command(name="daily")
async def daily_prefix(ctx):
    try:
        uid = ctx.author.id
        d = get_level_data(uid)
        if d.get("daily") == today():
            return await ctx.send("Daily udah di claim hari ini! Besok lagi ya!")
        d["daily"] = today()
        save_level_data(uid, d)
        add_coins(uid, CFG("daily_reward"))
        add_xp(uid, 20)
        await ctx.send(f"Daily claimed! {ctx.author.mention} +{CFG('daily_reward')} Coins +20 XP!")
    except Exception as e:
        log_error("DAILY", e)
@bot.command(name="coin")
async def coin_prefix(ctx, user: discord.Member = None):
    try:
        u = user or ctx.author
        await ctx.send(f"Coins {u.display_name}: {get_coins(u.id)}")
    except Exception as e:
        log_error("COIN", e)
@bot.command(name="stock")
async def stock_prefix(ctx):
    try:
        await ctx.send(embed=make_stock_embed())
    except Exception as e:
        log_error("STOCK", e)
@bot.command(name="promo")
async def promo_prefix(ctx, code: str = None):
    try:
        if code:
            p = check_promo(code)
            if p:
                await ctx.send(f"Promo {p['code']} AKTIF! Diskon {p['disc']} persen - {p['desc']}")
            else:
                await ctx.send("Promo gak ketemu / udah expired!")
        else:
            await ctx.send(embed=make_promo_embed())
    except Exception as e:
        log_error("PROMO", e)
@bot.command(name="cekpromo")
async def cekpromo_prefix(ctx, code: str):
    try:
        p = check_promo(code)
        await ctx.send(f"{code.upper()} - Diskon {p['disc']} persen - {p['desc']}" if p else "Promo gak ada!")
    except Exception as e:
        log_error("CEKPROMO", e)
@bot.command(name="calculator")
async def calc_prefix(ctx, harga: int = 100000, disc: int = 0):
    try:
        final = calc_price(harga, disc)
        await ctx.send(f"Harga: {format_rp(harga)} | Diskon: {disc} persen | Akhir: {format_rp(final)}")
    except Exception as e:
        log_error("CALC", e)
@bot.command(name="afk")
async def afk_prefix(ctx, *, alasan: str = "AFK"):
    try:
        set_afk(ctx.author.id, alasan)
        await ctx.send(f"{ctx.author.mention} AFK: {alasan}")
    except Exception as e:
        log_error("AFK_CMD", e)
@bot.command(name="orders")
async def orders_prefix(ctx):
    try:
        o = get_orders(ctx.author.id)
        txt = "\n".join([f"{x['produk']} - Rp {x['nominal']} - {x['time']}" for x in o[-5:]])
        await ctx.send(embed=discord.Embed(title="PESANAN KAMU", description=txt or "Belum ada pesanan!", color=BLUE))
    except Exception as e:
        log_error("ORDERS", e)
@bot.command(name="warns")
async def warns_prefix(ctx, user: discord.Member = None):
    try:
        u = user or ctx.author
        w = get_warns(u.id)
        await ctx.send(f"Warns {u.display_name}: {len(w)}")
    except Exception as e:
        log_error("WARNS", e)
@bot.command(name="blacklist")
async def bl_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if not user:
            return await ctx.send("Cara: !blacklist @user")
        add_blacklist(user.id)
        await ctx.send(f"{user.mention} di blacklist!")
    except Exception as e:
        log_error("BL", e)
@bot.command(name="unblacklist")
async def unbl_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if not user:
            return await ctx.send("Cara: !unblacklist @user")
        remove_blacklist(user.id)
        await ctx.send(f"{user.mention} di unblacklist!")
    except Exception as e:
        log_error("UNBL", e)
@bot.command(name="warn")
async def warn_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if not user:
            return await ctx.send("Cara: !warn @user Spam")
        n = add_warn(user.id, alasan, str(ctx.author.id))
        await ctx.send(f"{user.mention} di warn! Total: {n}")
    except Exception as e:
        log_error("WARN_CMD", e)
@bot.command(name="addstock")
async def addstock_prefix(ctx, kategori: str = "", jumlah: int = 0):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        total = add_stock(kategori.lower(), jumlah)
        await ctx.send(f"Stock {kategori} sekarang {total}!")
    except Exception as e:
        log_error("ADDSTOCK_CMD", e)
@bot.command(name="addpromo")
async def addpromo_prefix(ctx, code: str = "", disc: int = 10):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        d = load_promo()
        d.append({"code": code.upper(), "disc": disc, "desc": f"Diskon {disc} persen", "active": True})
        save_promo(d)
        await ctx.send(f"Promo {code.upper()} dibuat!")
    except Exception as e:
        log_error("ADDPROMO_CMD", e)
@bot.command(name="broadcast")
async def bc_prefix(ctx, *, pesan: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        await ctx.send(embed=discord.Embed(title=f"PENGUMUMAN - {CFG('shop_name')}", description=pesan, color=GOLD))
    except Exception as e:
        log_error("BC", e)
@bot.command(name="say")
async def say_prefix(ctx, *, pesan: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        await ctx.send(pesan)
        await safe_delete(ctx.message)
    except Exception as e:
        log_error("SAY", e)
@bot.command(name="clear")
async def clear_prefix(ctx, jumlah: int = 10):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        await ctx.channel.purge(limit=jumlah + 1)
        await ctx.send(f"{jumlah} pesan dihapus!", delete_after=5)
    except Exception as e:
        log_error("CLEAR", e)
@bot.command(name="kick")
async def kick_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if user:
            await user.kick(reason=alasan)
            await ctx.send(f"{user.mention} di kick!")
    except Exception as e:
        log_error("KICK", e)
@bot.command(name="ban")
async def ban_prefix(ctx, user: discord.Member = None, *, alasan: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if user:
            await user.ban(reason=alasan)
            await ctx.send(f"{user.mention} di ban!")
    except Exception as e:
        log_error("BAN", e)
@bot.command(name="unban")
async def unban_prefix(ctx, *, name: str = ""):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        bans = await ctx.guild.bans()
        for b in bans:
            if name.lower() in b.user.name.lower():
                await ctx.guild.unban(b.user)
                return await ctx.send(f"{b.user} di unban!")
        await ctx.send("User gak ketemu di ban list!")
    except Exception as e:
        log_error("UNBAN", e)
@bot.command(name="timeout")
async def timeout_prefix(ctx, user: discord.Member = None, menit: int = 10):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if user:
            await user.timeout(timedelta(minutes=menit))
            await ctx.send(f"{user.mention} di timeout {menit} menit!")
    except Exception as e:
        log_error("TIMEOUT", e)
@bot.command(name="untimeout")
async def untimeout_prefix(ctx, user: discord.Member = None):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if user:
            await user.timeout(None)
            await ctx.send(f"{user.mention} di unmute!")
    except Exception as e:
        log_error("UNTIMEOUT", e)
@bot.command(name="givecoins")
async def givecoins_prefix(ctx, user: discord.Member = None, jumlah: int = 0):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        if user:
            total = add_coins(user.id, jumlah)
            await ctx.send(f"Coins {user.mention} sekarang {total}!")
    except Exception as e:
        log_error("GIVECOINS_CMD", e)
@bot.command(name="reset-pricelist")
async def reset_pl_cmd(ctx):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!", delete_after=5)
        json.dump(PRICELIST_DEFAULT, open(PL_FILE, "w"), indent=2)
        await ctx.send("Pricelist di reset!")
    except Exception as e:
        log_error("RESET", e)
@bot.command(name="avatar")
async def avatar_prefix(ctx, user: discord.Member = None):
    try:
        u = user or ctx.author
        await ctx.send(embed=discord.Embed(title=f"Avatar {u.display_name}", color=PINK).set_image(url=u.display_avatar.url))
    except Exception as e:
        log_error("AVATAR", e)
@bot.command(name="banner")
async def banner_prefix(ctx):
    try:
        await ctx.send(embed=discord.Embed(title="Banner MIPI STORE", color=PINK).set_image(url=CFG("banner")))
    except Exception as e:
        log_error("BANNER_CMD", e)
@bot.command(name="invite")
async def invite_prefix(ctx):
    try:
        await ctx.send("Invite MIPI STORE: https://discord.gg/mipistore\nInvite teman kamu, dapet 200 Coins!")
    except Exception as e:
        log_error("INVITE", e)
@bot.command(name="rules")
async def rules_prefix(ctx):
    try:
        await ctx.send(embed=discord.Embed(title="PERATURAN - MIPI STORE", description="1. Dilarang menipu / scam\n2. Dilarang spam\n3. Hormati admin dan member lain\n4. Jangan TF sebelum admin konfirmasi\n5. Bukti TF wajib dikirim di tiket\n\nLanggar = Warn / Ban!", color=RED))
    except Exception as e:
        log_error("RULES", e)
@bot.command(name="open")
async def open_prefix(ctx):
    try:
        await ctx.send("MIPI STORE BUKA! Silakan order! Ketik !ticket buat order!")
    except Exception as e:
        log_error("OPEN", e)
@bot.command(name="close")
async def close_prefix(ctx):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        await ctx.send("MIPI STORE TUTUP sementara! Besok buka lagi ya!")
    except Exception as e:
        log_error("CLOSE_CMD", e)
@bot.command(name="maintenance")
async def maint_prefix(ctx):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        c = load_cfg()
        c["maintenance"] = not c.get("maintenance", False)
        save_cfg(c)
        await ctx.send(f"Maintenance: {'ON' if c['maintenance'] else 'OFF'}")
    except Exception as e:
        log_error("MAINT", e)
@bot.command(name="welcome")
async def welcome_prefix(ctx):
    try:
        await ctx.send(embed=make_welcome_embed(ctx.author), view=WelcomeView())
    except Exception as e:
        log_error("WELCOME_CMD", e)
@bot.command(name="giveaway")
async def giveaway_prefix(ctx, *, hadiah: str = "100 Robux"):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        gid = nxt(GIVE_FILE)
        d = jload(GIVE_FILE, {})
        d[str(gid)] = {"prize": hadiah, "host": str(ctx.author.id), "joined": [], "time": now_str(), "menit": 60}
        jsave(GIVE_FILE, d)
        await ctx.send(embed=discord.Embed(title=f"GIVEAWAY - {hadiah}", description=f"Host: {ctx.author.mention}\nDurasi: 60 menit\n\nKlik tombol di bawah buat ikut!", color=GOLD), view=GiveawayView(gid))
    except Exception as e:
        log_error("GIVEAWAY_CMD", e)
@bot.command(name="endgiveaway")
async def endgiveaway_prefix(ctx, gid: int = 0):
    try:
        if not is_admin_ctx(ctx):
            return await ctx.send("Admin only!")
        d = jload(GIVE_FILE, {})
        g = d.get(str(gid))
        if not g:
            return await ctx.send("Giveaway gak ketemu! Cek ID nya!")
        if not g["joined"]:
            return await ctx.send("Belum ada yang join!")
        win = random.choice(g["joined"])
        await ctx.send(f"🎉 Giveaway {g['prize']} selesai! Pemenang: <@{win}>! Hubungi admin buat klaim!")
        del d[str(gid)]
        jsave(GIVE_FILE, d)
    except Exception as e:
        log_error("ENDGIVE", e)
@bot.event
async def on_ready():
    try:
        bot.add_view(TicketView())
        bot.add_view(TicketControlView())
        bot.add_view(MegaPanelView())
        bot.add_view(WelcomeView())
        bot.add_view(PricelistFallbackView())
        bot.add_view(PayView())
        print(f"Bot online sebagai {bot.user} | Server: {GUILD_ID}")
    except Exception as e:
        log_error("ON_READY", e)
if __name__ == "__main__":
    try:
        if not TOKEN:
            print("DISCORD_TOKEN GAK KETEMU!")
        else:
            print("MIPI STORE Bot Starting...")
            bot.run(TOKEN)
    except Exception as e:
        log_error("BOT_RUN", e)
