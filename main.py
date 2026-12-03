import discord
from discord.ext import commands
from discord import app_commands
import asyncio,json,os,traceback,random,math,time
from datetime import datetime,timedelta
TOKEN=os.getenv("DISCORD_TOKEN")
GUILD_ID=1577133772325781554
GUILD=discord.Object(id=GUILD_ID)
intents=discord.Intents.default();intents.message_content=True;intents.members=True;intents.guilds=True;intents.dm_messages=True;intents.presences=True
bot=commands.Bot(command_prefix="!",intents=intents)
ADMIN_IDS=[123456789012345678]
LOG_CHANNEL_ID=1577221997166067754;VOUCH_CHANNEL_ID=1561769924085686384;REPUTATION_CHANNEL_ID=1577220129840955422;WELCOME_CHANNEL_ID=1577133772325781554
BANNER_MIPI="https://raw.githubusercontent.com/mipistore/mipi-music-bot/main/IMG_7920.jpeg"
def is_admin_slash(i): return i.user.id in ADMIN_IDS or (i.guild and i.user.guild_permissions.administrator)
def is_admin_ctx(ctx): return ctx.author.id in ADMIN_IDS or ctx.author.guild_permissions.administrator
PINK=0xFF70A6;BLUE=0x5865F2;DARK=0x2B2D31;MODERN=0x1E1F22;GREEN=0x57F287;GOLD=0xFEE75C;RED=0xED4245;PURPLE=0x9B59B6;ORANGE=0xE67E22
PL_FILE="pricelist.json";TICKET_FILE="ticket_counter.json";VOUCH_FILE="vouch_counter.json";REP_FILE="reputation_counter.json";EMOJI_FILE="emoji_config.json";CFG_FILE="config.json";PAY_FILE="pay_config.json";STOCK_FILE="stock.json";PROMO_FILE="promo.json";GIVE_FILE="giveaway.json";LEVEL_FILE="level.json";DAILY_FILE="daily.json";AFK_FILE="afk.json";REMIND_FILE="remind.json";ORDER_FILE="orders.json";BLACKLIST_FILE="blacklist.json";COUPON_FILE="coupon.json";FEEDBACK_FILE="feedback.json";SUGGEST_FILE="suggest.json";REPORT_FILE="report.json";WARN_FILE="warn.json";MUTE_FILE="mute.json";XP_FILE="xp.json";COIN_FILE="coin.json";INV_FILE="inventory.json";SHOP_FILE="shop.json";QUEST_FILE="quest.json";EVENT_FILE="event.json";POLL_FILE="poll.json";TICKET_CFG="ticket_cfg.json";WELCOME_CFG="welcome_cfg.json"
def log_error(t,e): print(f"❌ [{t}] {e}");traceback.print_exc()
async def safe_send_interaction(i,**k):
    try:
        if not i.response.is_done(): await i.response.send_message(**k)
        else: await i.followup.send(**k)
        return True
    except Exception as e: log_error("SAFE_SEND",e);return False
async def safe_delete(m):
    try: await m.delete()
    except: pass
async def safe_dm(u,**k):
    try: await u.send(**k);return True
    except: return False
def now_str(): return datetime.now().strftime("%m/%d/%y %H:%M")
def today(): return datetime.now().strftime("%Y-%m-%d")
def jload(f,default):
    try: return json.load(open(f))
    except: return default
def jsave(f,d):
    try: json.dump(d,open(f,"w"),indent=2)
    except Exception as e: log_error("JSAVE",e)
@bot.event
async def on_command_error(ctx,error):
    if isinstance(error,commands.CommandNotFound): return
    log_error(f"PREFIX {ctx.command}",error)
    try: await ctx.send("❌ Ada error, coba lagi ya!",delete_after=10)
    except: pass
@bot.event
async def on_app_command_error(i,error):
    log_error(f"SLASH {i.command.name if i.command else '?'}",error)
    try:
        if not i.response.is_done(): await i.response.send_message("❌ Ada error, coba lagi ya!",ephemeral=True)
        else: await i.followup.send("❌ Ada error, coba lagi ya!",ephemeral=True)
    except: pass
CFG_DEFAULT={"banner":BANNER_MIPI,"welcome_on":True,"dm_promo_on":True,"dm_review_on":True,"auto_vouch":True,"welcome_text":"Selamat Datang di MIPI STORE!","promo_text":"Halo! Lagi cari Robux murah & aman? MIPI STORE tempatnya!","color":MODERN,"ticket_category":"TICKET","shop_name":"MIPI STORE","owner":"RafixMP","prefix":"!","maintenance":False,"auto_role":None,"log_on":True,"level_on":True,"daily_on":True,"giveaway_on":True,"promo_on":True,"stock_on":True,"afk_on":True,"suggest_on":True,"report_on":True,"warn_on":True,"coin_on":True,"quest_on":True,"event_on":True,"poll_on":True,"feedback_on":True,"blacklist_on":True,"coupon_on":True,"order_on":True}
def load_cfg():
    try:
        d=json.load(open(CFG_FILE))
        for k,v in CFG_DEFAULT.items():
            if k not in d: d[k]=v
        return d
    except: json.dump(CFG_DEFAULT,open(CFG_FILE,"w"),indent=2);return CFG_DEFAULT
def save_cfg(d):
    try: json.dump(d,open(CFG_FILE,"w"),indent=2)
    except Exception as e: log_error("SAVE_CFG",e)
def CFG(k): return load_cfg().get(k,CFG_DEFAULT.get(k))
PAY_DEFAULT={"qris_url":BANNER_MIPI,"qris_name":"MIPI STORE","dana":"0812-XXXX-XXXX","dana_name":"Rafii","ovo":"0812-XXXX-XXXX","ovo_name":"Rafii","gopay":"0812-XXXX-XXXX","gopay_name":"Rafii","bank":"BCA - 1234567890 a.n Rafii","bank2":"DANA - 0812XXXXXXX a.n Rafii","pulsa":"0812-XXXX-XXXX (Telkomsel)","shopeepay":"0812-XXXX-XXXX","note":"• Kirim bukti TF ke tiket!\n• Jangan TF sebelum admin konfirmasi!\n• Cek nama penerima sebelum TF!"}
def load_pay():
    try:
        d=json.load(open(PAY_FILE))
        for k,v in PAY_DEFAULT.items():
            if k not in d: d[k]=v
        return d
    except: json.dump(PAY_DEFAULT,open(PAY_FILE,"w"),indent=2);return PAY_DEFAULT
def save_pay(d):
    try: json.dump(d,open(PAY_FILE,"w"),indent=2)
    except Exception as e: log_error("SAVE_PAY",e)
def PAY(k): return load_pay().get(k,PAY_DEFAULT.get(k,"-"))
EMOJI_DEFAULT={"ticket":"🎫","close":"🔒","claim":"🛡️","done":"✅","pricelist":"🏷️","vouch":"📌","vouch_star":"⭐","reputation":"⭐","buyer":"👤","produk":"➕","nominal":"🪙","tanggal":"📅","status":"✅","testi":"🎫","thanks":"🌟","fire":"🔥","crown":"👑","rocket":"🚀","diamond":"💎","pay":"💳","qris":"📱","stock":"📦","promo":"🎉","giveaway":"🎁","daily":"📅","level":"📈","coin":"🪙","quest":"🎯","event":"🎪","poll":"📊","afk":"💤","suggest":"💡","report":"🚨","warn":"⚠️","order":"🛒","help":"❓","info":"ℹ️","check":"✅","cross":"❌","star":"⭐","heart":"❤️","music":"🎵","game":"🎮","shop":"🏪","cart":"🛒","gift":"🎁","bell":"🔔","key":"🔑","lock":"🔒","unlock":"🔓","shield":"🛡️","sword":"⚔️","trophy":"🏆","medal":"🏅","gem":"💎","money":"💰","bank":"🏦","phone":"📱","mail":"📧","link":"🔗","search":"🔍","settings":"⚙️","tools":"🛠️","pin":"📌","tag":"🏷️","book":"📚","pencil":"✏️","trash":"🗑️","refresh":"🔄","plus":"➕","minus":"➖","up":"⬆️","down":"⬇️","left":"⬅️","right":"➡️","home":"🏠","user":"👤","users":"👥","admin":"👑","mod":"🛡️","bot":"🤖","online":"🟢","offline":"⚫","idle":"🟡","dnd":"🔴"}
def load_emoji():
    try:
        d=json.load(open(EMOJI_FILE))
        for k,v in EMOJI_DEFAULT.items():
            if k not in d: d[k]=v
        return d
    except: json.dump(EMOJI_DEFAULT,open(EMOJI_FILE,"w"),indent=2);return EMOJI_DEFAULT
def save_emoji(d):
    try: json.dump(d,open(EMOJI_FILE,"w"),indent=2)
    except: pass
def E(k):
    try: return load_emoji().get(k,EMOJI_DEFAULT.get(k,"✨"))
    except: return "✨"
STOCK_DEFAULT={"vilog":10000,"send":10000,"payout":5000,"nitro":5,"offsale":20,"limited":10,"serverboost":100,"robloxplus":50,"jasabot":999,"jasasetup":999,"perbaikidc":999}
def load_stock(): return jload(STOCK_FILE,STOCK_DEFAULT)
def save_stock(d): jsave(STOCK_FILE,d)
def get_stock(k): return load_stock().get(k,0)
def add_stock(k,n):
    d=load_stock();d[k]=d.get(k,0)+n;save_stock(d);return d[k]
PROMO_DEFAULT=[{"code":"MIPI10","disc":10,"desc":"Diskon 10% All Item","active":True},{"code":"WELCOME20","disc":20,"desc":"Diskon 20% Buat Member Baru","active":True},{"code":"SULTAN50","disc":50,"desc":"Diskon 50% Sultan","active":False}]
def load_promo(): return jload(PROMO_FILE,PROMO_DEFAULT)
def save_promo(d): jsave(PROMO_FILE,d)
def check_promo(code):
    for p in load_promo():
        if p["code"].lower()==code.lower() and p.get("active",True): return p
    return None
COUPON_DEFAULT={"MIPI10":10,"WELCOME20":20,"GACOR":15,"SULTAN":25}
def load_coupon(): return jload(COUPON_FILE,COUPON_DEFAULT)
def save_coupon(d): jsave(COUPON_FILE,d)
PRICELIST_DEFAULT={"vilog":{"title":"Robux Vilog","emoji":"📁","items":"• 100 Robux - Rp 18.500\n• 200 Robux - Rp 35.000\n• 300 Robux - Rp 51.000\n• 400 Robux - Rp 68.000\n• 500 Robux - Rp 80.000\n• 600 Robux - Rp 97.000\n• 700 Robux - Rp 114.000\n• 800 Robux - Rp 132.000\n• 900 Robux - Rp 151.000\n• 1000 Robux - Rp 160.000\n• 1500 Robux - Rp 245.000\n• 2000 Robux - Rp 310.000\n• 5000 Robux - Rp 775.000\n• 10000 Robux - Rp 1.500.000"},"send":{"title":"Robux Send","emoji":"📁","items":"• 100 Robux - Rp 15.500\n• 200 Robux - Rp 31.000\n• 300 Robux - Rp 46.500\n• 400 Robux - Rp 62.000\n• 500 Robux - Rp 73.000\n• 600 Robux - Rp 88.000\n• 700 Robux - Rp 108.000\n• 800 Robux - Rp 118.000\n• 900 Robux - Rp 133.000\n• 1000 Robux - Rp 145.000\n• 1500 Robux - Rp 218.000\n• 2000 Robux - Rp 290.000\n• 5000 Robux - Rp 725.000\n• 10000 Robux - Rp 1.450.000"},"payout":{"title":"Robux Payout","emoji":"📁","items":"• 500 Robux - Rp 67.500\n• 1000 Robux - Rp 135.000\n• 1500 Robux - Rp 202.500\n• 2000 Robux - Rp 270.000\n• 5000 Robux - Rp 675.000\n• 10000 Robux - Rp 1.350.000\n• Min Order 500 | Rate 135"},"serverboost":{"title":"Server Boost","emoji":"📁","items":"• [1 BULAN]\n• 2x Boost - Rp 25.000\n• 4x Boost - Rp 40.000\n• 6x Boost - Rp 55.000\n• 14x Boost - Rp 120.000\n• [3 BULAN]\n• 2x Boost - Rp 35.000\n• 4x Boost - Rp 60.000\n• 6x Boost - Rp 85.000\n• 14x Boost - Rp 165.000\n• 20x Boost - Rp 200.000"},"nitro":{"title":"Nitro Boost - Via Login","emoji":"📁","items":"• Nitro Boost 1 Bulan - HABIS (Harga Asli Rp 20.000)\n• Nitro Boost 3 Bulan - Rp 35.000"},"robloxplus":{"title":"Roblox Plus","emoji":"📁","items":"• Roblox Plus - Chat Admin Untuk Harga\n• Fast & Aman"},"offsale":{"title":"Item Offsale","emoji":"📁","items":"• [BEST SELLER]\n• Evil Clown Mask - Rp 130.000\n• Delinquent Demon - Rp 230.000\n• Doggy Backpack - Rp 75.000\n• Flaming Hot Chip Head - Rp 105.000\n• Sparkling Robux Shades - Rp 80.000\n• [CATALOG]\n• Knife Crown - Rp 45.000\n• Mardi Gras Steampunk Mask - Rp 70.000\n• Cyberpunk Wolf Hat - Rp 120.000\n• Hungry Orca - Rp 40.000\n• Raven Hunter Hood - Rp 50.000\n• Void Sheep Shoulder Pet - Rp 30.000\n• Clutch Missile Launcher - Rp 45.000\n• Arsenal Bundle - Rp 160.000\n• Freaky Ply Face - Rp 25.000\n• Virtual Nomad Bundle - Rp 30.000\n• World Zero Void Sheep Bundle - Rp 75.000\n• Tech Head Hat - Rp 150.000\n• Futuristic Mech Sled - Rp 70.000\n• Tiki Shoulder Buddy - Rp 125.000\n• Irradiated Sea Monster Hood - Rp 170.000\n• Plasma Wings - Rp 370.000\n• Horus Wings - Rp 420.000\n• Quartz Bird - Rp 430.000\n• Exclusive Bananadier Skin - Rp 450.000\n• Ravenous Witch Hat - Rp 820.000\n• [PREMIUM]\n• Snow Covered Ice Wings - Rp 650.000\n• Blue Steel Mohawk Helmet - Rp 630.000\n• Anubis Headdress - Rp 630.000\n• Lion Sallet - Rp 635.000\n• The Horse Fair Horse - Rp 630.000\n• Coconut Pauldrons - Rp 950.000\n• Hovering UFO - Rp 1.100.000\n• Peanut Butter and Jelly Hat - Rp 1.650.000\n• Bubbler Headphones - Rp 3.500.000"},"limited":{"title":"Item Limited 8-BIT","emoji":"📁","items":"• Royal Crown - Rp 2.300.000\n• Hp Bar - Rp 850.000\n• Tabby Cat - Rp 750.000\n• Extra - Rp 700.000\n• Coin - Rp 700.000\n• ALL ITEM CLEAN, BERGARANSI - READY"},"jasabot":{"title":"Jasa Buat Bot","emoji":"📁","items":"• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000\n• GOD - Rp 500.000"},"jasasetup":{"title":"Jasa Setup DC","emoji":"📁","items":"• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000"},"perbaikidc":{"title":"Perbaiki DC Dan Tambah Sistem","emoji":"📁","items":"• [PERBAIKI]\n• Perbaiki Biasa - Rp 15.000\n• Perbaiki Susah - Rp 50.000\n• [TAMBAH SISTEM]\n• Tambah Simple - Rp 15.000\n• Tambah Sedang - Rp 30.000\n• Tambah Banyak - Rp 50.000"}}
def load_pl():
    try:
        d=json.load(open(PL_FILE));old={"via_username","via_login","via_komunitas","plus","gig","gamepass","akun"}
        if not isinstance(d,dict) or len(d)==0 or any(k in d for k in old): json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);return PRICELIST_DEFAULT
        return {k:{"title":v.get("title") or k.upper(),"emoji":v.get("emoji") or "📁","items":v.get("items") or "• Barang baru - Rp 0"} for k,v in d.items() if isinstance(v,dict)}
    except: json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);return PRICELIST_DEFAULT
def save_pl(d):
    try: json.dump(d,open(PL_FILE,"w"),indent=2)
    except Exception as e: log_error("SAVE_PL",e)
for f,default in [(PL_FILE,PRICELIST_DEFAULT),(EMOJI_FILE,EMOJI_DEFAULT),(CFG_FILE,CFG_DEFAULT),(PAY_FILE,PAY_DEFAULT),(STOCK_FILE,STOCK_DEFAULT),(PROMO_FILE,PROMO_DEFAULT),(COUPON_FILE,COUPON_DEFAULT)]:
    if not os.path.exists(f):
        try: json.dump(default,open(f,"w"),indent=2)
        except: pass
def cnt(f):
    try: return json.load(open(f))["count"]
    except: return 0
def save_cnt(f,n):
    try: json.dump({"count":n},open(f,"w"))
    except: pass
def nxt(f): n=cnt(f)+1;save_cnt(f,n);return n
def get_level_data(uid):
    d=jload(LEVEL_FILE,{})
    return d.get(str(uid),{"xp":0,"level":1,"coins":0,"daily":None,"warns":0,"orders":0,"total_spent":0})
def save_level_data(uid,data):
    d=jload(LEVEL_FILE,{});d[str(uid)]=data;jsave(LEVEL_FILE,d);return data
def add_xp(uid,amount):
    d=get_level_data(uid);d["xp"]+=amount
    need=d["level"]*100
    leveled=False
    while d["xp"]>=need: d["xp"]-=need;d["level"]+=1;need=d["level"]*100;leveled=True
    save_level_data(uid,d);return d,leveled
def get_coins(uid): return get_level_data(uid).get("coins",0)
def add_coins(uid,n):
    d=get_level_data(uid);d["coins"]=d.get("coins",0)+n;save_level_data(uid,d);return d["coins"]
def sub_coins(uid,n):
    d=get_level_data(uid)
    if d.get("coins",0)<n: return False
    d["coins"]-=n;save_level_data(uid,d);return True
def get_afk(uid): return jload(AFK_FILE,{}).get(str(uid))
def set_afk(uid,reason):
    d=jload(AFK_FILE,{});d[str(uid)]={"reason":reason,"time":now_str()};jsave(AFK_FILE,d)
def del_afk(uid):
    d=jload(AFK_FILE,{})
    if str(uid) in d: del d[str(uid)];jsave(AFK_FILE,d)
def get_warns(uid): return jload(WARN_FILE,{}).get(str(uid),[])
def add_warn(uid,reason,by):
    d=jload(WARN_FILE,{});lst=d.get(str(uid),[]);lst.append({"reason":reason,"by":by,"time":now_str()});d[str(uid)]=lst;jsave(WARN_FILE,d);return len(lst)
def is_blacklisted(uid): return str(uid) in jload(BLACKLIST_FILE,[])
def add_blacklist(uid):
    d=jload(BLACKLIST_FILE,[])
    if str(uid) not in d: d.append(str(uid));jsave(BLACKLIST_FILE,d)
def remove_blacklist(uid):
    d=jload(BLACKLIST_FILE,[])
    if str(uid) in d: d.remove(str(uid));jsave(BLACKLIST_FILE,d)
def add_order(uid,produk,nominal):
    d=jload(ORDER_FILE,[]);d.append({"user":str(uid),"produk":produk,"nominal":nominal,"time":now_str(),"status":"done"});jsave(ORDER_FILE,d);return len(d)
def get_orders(uid): return [o for o in jload(ORDER_FILE,[]) if o["user"]==str(uid)]
def add_suggest(uid,text):
    d=jload(SUGGEST_FILE,[]);d.append({"user":str(uid),"text":text,"time":now_str(),"votes":0});jsave(SUGGEST_FILE,d);return len(d)
def add_report(uid,target,reason):
    d=jload(REPORT_FILE,[]);d.append({"user":str(uid),"target":str(target),"reason":reason,"time":now_str()});jsave(REPORT_FILE,d);return len(d)
def add_feedback(uid,rating,text):
    d=jload(FEEDBACK_FILE,[]);d.append({"user":str(uid),"rating":rating,"text":text,"time":now_str()});jsave(FEEDBACK_FILE,d);return len(d)
def calc_price(base,disc): return int(base*(100-disc)/100)
def format_rp(n): return f"Rp {int(n):,}".replace(",",".")
def parse_rp(s):
    try: return int(s.replace("Rp","").replace("rp","").replace(".","").replace(",","").replace(" ","").strip())
    except: return 0
def random_promo(): return random.choice(["MIPI10","WELCOME20","GACOR","SULTAN"])
def random_gift(): return random.choice(["100 Robux","Nitro 1 Bulan","Server Boost 2x","Coin 1000","XP 500"])
ticket_data={};review_data={};giveaway_data={};poll_data={};reminder_tasks={}
def make_vouch_embed(num,buyer,produk,rating,ulasan,seller,tid):
    stars=E("vouch_star")*max(1,min(5,rating));e=discord.Embed(title=f"{E('vouch')} VOUCH #{num} • {CFG('shop_name')}",description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('buyer')} **Pelanggan:** {buyer}\n{E('produk')} **Produk:** `{produk}`\n{E('vouch_star')} **Rating:** {stars} `( {rating} / 5 )`\n{E('thanks')} **Ulasan:** `{ulasan}`\n{E('claim')} **Seller:** `{seller}`\n{E('testi')} **ID Tiket:** `{tid}`\n\n━━━━━━━━━━━━━━━━━━━━━━",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} • Terima Kasih Sudah Percaya!");return e
def make_rep_embed(num,buyer,produk,nominal,tgl):
    e=discord.Embed(title=f"{E('reputation')} PESANAN SELESAI • {CFG('shop_name')}",description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('testi')} **No Testi:** `#{num}`\n{E('buyer')} **Pembeli:** {buyer}\n{E('produk')} **Produk:** `{produk}`\n{E('nominal')} **Nominal:** `Rp {nominal}`\n{E('tanggal')} **Tanggal:** `{tgl}`\n{E('status')} **Status:** `Done ✅`\n\n━━━━━━━━━━━━━━━━━━━━━━\n\n{E('thanks')} *Terima kasih sudah membeli dan mempercayai toko kami!*",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=CFG("shop_name"));return e
def make_ticket_panel(): return discord.Embed(title=f"{E('ticket')} PUSAT TIKET • {CFG('shop_name')}",description="━━━━━━━━━━━━━━━━━━━━━━━━━━\n\nTiket ini digunakan khusus untuk pemesanan produk dan bantuan layanan transaksi resmi **MIPI STORE**.\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*\n🔹 *Fast Respon • Aman • Terpercaya*",color=DARK)
def make_welcome_embed(member):
    e=discord.Embed(title=f"👋 {CFG('welcome_text')}",description=f"Halo {member.mention}, selamat datang di **{CFG('shop_name')}**! 🎉\n\n🔥 **Robux Termurah & Teraman!**\n💎 **Nitro • Boost • Item Limited • Jasa Bot**\n⭐ **100% Aman, Fast Respon, Banyak Testi!**\n\n👇 **Mau belanja? Klik tombol di bawah!**",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} • Member ke-{member.guild.member_count}");return e
def make_topsultan_embed():
    e=discord.Embed(title=f"👑 TOP SULTAN • {CFG('shop_name')}",description="**Daftar Sultan Teratas!**\n\n🥇 **#1 -** ...\n🥈 **#2 -** ...\n🥉 **#3 -** ...\n\n-# *• Terima kasih sudah jadi sultan!*",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
def make_order_embed(): return discord.Embed(title=f"🛒 CARA ORDER • {CFG('shop_name')}",description="**Gampang banget! Ikutin 3 langkah ini:**\n\n**1️⃣ Buka Tiket**\nKlik tombol `Buka Tiket` / ketik `!ticket`\n\n**2️⃣ Isi Form**\nIsi produk + jumlah yang mau dibeli\n\n**3️⃣ Bayar**\nKetik `!pay` buat liat pembayaran, TF, kirim bukti di tiket!\n\n**4️⃣ Tunggu Diproses**\nAdmin langsung proses, cepet banget! 🔥\n\n👇 **Langsung order sekarang!**",color=PINK)
def make_pay_embed():
    p=load_pay();e=discord.Embed(title=f"💳 PEMBAYARAN • {CFG('shop_name')}",description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n**Silakan pilih metode pembayaran di bawah:**\n\n📱 **QRIS (All Payment)**\n> `{p['qris_name']}` - Scan QR di bawah\n\n💙 **DANA**\n> `{p['dana']}` a.n `{p['dana_name']}`\n\n💜 **OVO**\n> `{p['ovo']}` a.n `{p['ovo_name']}`\n\n💚 **GOPAY**\n> `{p['gopay']}` a.n `{p['gopay_name']}`\n\n🏦 **TRANSFER BANK**\n> `{p['bank']}`\n> `{p['bank2']}`\n\n🛍️ **SHOPEEPAY**\n> `{p['shopeepay']}`\n\n📞 **PULSA**\n> `{p['pulsa']}`\n\n━━━━━━━━━━━━━━━━━━━━━━\n\n{p['note']}",color=GREEN)
    if p.get("qris_url"): e.set_image(url=p["qris_url"])
    e.set_footer(text=f"{CFG('shop_name')} • Cek Nama Penerima Sebelum TF!");return e
def make_stock_embed():
    s=load_stock();txt="\n".join([f"📦 **{k.upper()}** - `{v}` stok" for k,v in s.items()]);e=discord.Embed(title=f"📦 STOCK • {CFG('shop_name')}",description=txt+"\n\n-# *Stock update otomatis!*",color=BLUE)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
def make_promo_embed():
    promos=load_promo();txt="\n".join([f"🎉 **{p['code']}** - Diskon {p['disc']}% - {p['desc']} - `{'AKTIF' if p.get('active') else 'OFF'}`" for p in promos]);e=discord.Embed(title=f"🎉 PROMO • {CFG('shop_name')}",description=txt+"\n\nKetik `!promo KODE` buat cek promo!",color=GOLD);return e
def make_help_embed():
    return discord.Embed(title=f"❓ HELP • {CFG('shop_name')}",description="**🛒 BELANJA:**\n`!pricelist` `!pay` `!stock` `!promo` `!order` `!ticket` `!cekharga`\n\n**⭐ VOUCH:**\n`!rate` `!vouch` `!testi` `!feedback`\n\n**🎮 FUN:**\n`!daily` `!level` `!leaderboard` `!coin` `!quest` `!giveaway` `!poll` `!afk` `!suggest` `!report`\n\n**🛠️ TOOLS:**\n`!calculator` `!reminder` `!cekpromo` `!cekstock` `!info` `!ping`\n\n**⚙️ ADMIN:**\n`!panel` `!addstock` `!addpromo` `!addcoupon` `!warn` `!blacklist`",color=PINK)
def make_info_embed(guild):
    return discord.Embed(title=f"ℹ️ INFO SERVER • {guild.name}",description=f"👥 Member: `{guild.member_count}`\n📅 Dibuat: `{guild.created_at.strftime('%d/%m/%Y')}`\n👑 Owner: `{guild.owner}`\n🏪 Toko: `{CFG('shop_name')}`\n🎫 Total Tiket: `{cnt(TICKET_FILE)}`\n📌 Total Vouch: `{cnt(VOUCH_FILE)}`",color=BLUE)
def make_profile_embed(user):
    d=get_level_data(user.id);e=discord.Embed(title=f"👤 PROFILE • {user.display_name}",description=f"⭐ Level: `{d['level']}`\n✨ XP: `{d['xp']}` / `{d['level']*100}`\n🪙 Coins: `{d['coins']}`\n🛒 Orders: `{d.get('orders',0)}`\n💰 Total Belanja: `Rp {d.get('total_spent',0):,}`\n⚠️ Warns: `{len(get_warns(user.id))}`",color=PURPLE)
    try: e.set_thumbnail(url=user.display_avatar.url)
    except: pass
    return e
@bot.event
async def on_member_join(member):
    try:
        if not CFG("welcome_on"): return
        ch=bot.get_channel(WELCOME_CHANNEL_ID)
        if ch is None:
            try: ch=await bot.fetch_channel(WELCOME_CHANNEL_ID)
            except: ch=None
        if ch: await ch.send(content=f"👋 {member.mention} baru join! Selamat datang!",embed=make_welcome_embed(member),view=WelcomeView())
        if CFG("dm_promo_on"):
            try:
                e=discord.Embed(title=f"👋 Halo {member.display_name}! Selamat Datang di {CFG('shop_name')}!",description=f"{CFG('promo_text')}\n\n🔥 **Promo Hari Ini:**\n• Robux Send Mulai Rp 15.500!\n• Payout Rate 135!\n• Nitro 3 Bulan Cuma Rp 35.000!\n\n👇 **Ketik !pay buat liat pembayaran, !ticket buat order!**",color=PINK)
                if CFG("banner"): e.set_image(url=CFG("banner"))
                await member.send(embed=e,view=WelcomeView())
            except: pass
        add_coins(member.id,50)
    except Exception as e: log_error("WELCOME",e)
@bot.event
async def on_message(msg):
    try:
        if msg.author.bot: return
        if is_blacklisted(msg.author.id): return
        if CFG("level_on"):
            d,leveled=add_xp(msg.author.id,random.randint(1,5))
            if leveled:
                try: await msg.channel.send(f"🎉 {msg.author.mention} naik ke **Level {d['level']}**! +100 Coins!",delete_after=10)
                except: pass
                add_coins(msg.author.id,100)
        afk=get_afk(msg.author.id)
        if afk: del_afk(msg.author.id);await msg.channel.send(f"👋 Welcome back {msg.author.mention}! AFK dimatikan.",delete_after=5)
        for u in msg.mentions:
            a=get_afk(u.id)
            if a: await msg.channel.send(f"💤 {u.mention} lagi AFK: `{a['reason']}` - {a['time']}",delete_after=10)
        await bot.process_commands(msg)
    except Exception as e: log_error("ON_MESSAGE",e)
@bot.event
async def on_member_remove(member):
    try:
        ch=bot.get_channel(WELCOME_CHANNEL_ID)
        if ch: await ch.send(f"👋 {member.display_name} keluar dari server. Bye bye! 😢",delete_after=30)
    except: pass
class WelcomeView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Lihat Pricelist",style=discord.ButtonStyle.primary,emoji="🏷️",custom_id="welcome_pricelist")
    async def p(self,i,b):
        try: await i.response.send_message(view=make_pricelist_layout(),ephemeral=True)
        except: await safe_send_interaction(i,content="Cek channel pricelist ya!",ephemeral=True)
    @discord.ui.button(label="Buka Tiket / Order",style=discord.ButtonStyle.success,emoji="🎫",custom_id="welcome_ticket")
    async def t(self,i,b):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("WELCOME_TICKET",e)
    @discord.ui.button(label="Lihat Pembayaran",style=discord.ButtonStyle.secondary,emoji="💳",custom_id="welcome_pay")
    async def pay(self,i,b):
        try: await i.response.send_message(embed=make_pay_embed(),view=PayView(),ephemeral=True)
        except: pass
    @discord.ui.button(label="Cara Order",style=discord.ButtonStyle.secondary,emoji="🛒",custom_id="welcome_order")
    async def o(self,i,b):
        try: await i.response.send_message(embed=make_order_embed(),ephemeral=True)
        except: pass
    @discord.ui.button(label="Claim Daily",style=discord.ButtonStyle.success,emoji="📅",custom_id="welcome_daily")
    async def d(self,i,b):
        try: await do_daily(i)
        except Exception as e: log_error("WELCOME_DAILY",e)
async def do_daily(i):
    uid=i.user.id;d=get_level_data(uid)
    if d.get("daily")==today(): return await i.response.send_message("❌ Daily udah di claim hari ini! Besok lagi ya!",ephemeral=True)
    d["daily"]=today();save_level_data(uid,d);add_coins(uid,100);add_xp(uid,20);await i.response.send_message("🎉 Daily claimed! +100 Coins +20 XP!",ephemeral=True)
class PayView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="QRIS",style=discord.ButtonStyle.primary,emoji="📱",custom_id="pay_qris")
    async def q(self,i,b):
        try: p=load_pay();e=discord.Embed(title=f"📱 QRIS • {CFG('shop_name')}",description=f"Scan QR di bawah ya!\n\n**Nama:** `{p['qris_name']}`\n**Support:** DANA, OVO, GOPAY, ShopeePay, Bank, dll!\n\nKirim bukti TF di tiket ya!",color=GREEN)
        except Exception as e: log_error("PAY_QRIS",e);e=discord.Embed(title="QRIS",description="Scan QR ya!",color=GREEN)
        if PAY("qris_url"): e.set_image(url=PAY("qris_url"))
        try: await i.response.send_message(embed=e,ephemeral=True)
        except: pass
    @discord.ui.button(label="DANA",style=discord.ButtonStyle.primary,emoji="💙",custom_id="pay_dana")
    async def d(self,i,b):
        try: await i.response.send_message(f"💙 **DANA**\nNomor: `{PAY('dana')}`\nNama: `{PAY('dana_name')}`",ephemeral=True)
        except: pass
    @discord.ui.button(label="OVO",style=discord.ButtonStyle.primary,emoji="💜",custom_id="pay_ovo")
    async def o(self,i,b):
        try: await i.response.send_message(f"💜 **OVO**\nNomor: `{PAY('ovo')}`\nNama: `{PAY('ovo_name')}`",ephemeral=True)
        except: pass
    @discord.ui.button(label="GOPAY",style=discord.ButtonStyle.success,emoji="💚",custom_id="pay_gopay")
    async def g(self,i,b):
        try: await i.response.send_message(f"💚 **GOPAY**\nNomor: `{PAY('gopay')}`\nNama: `{PAY('gopay_name')}`",ephemeral=True)
        except: pass
    @discord.ui.button(label="Transfer Bank",style=discord.ButtonStyle.secondary,emoji="🏦",custom_id="pay_bank")
    async def bank(self,i,b):
        try: await i.response.send_message(f"🏦 **BANK**\n`{PAY('bank')}`\n`{PAY('bank2')}`",ephemeral=True)
        except: pass
    @discord.ui.button(label="Buka Tiket",style=discord.ButtonStyle.success,emoji="🎫",custom_id="pay_ticket")
    async def t(self,i,b):
        try: await i.response.send_modal(TicketFormModal())
        except: pass
    @discord.ui.button(label="Cek Promo",style=discord.ButtonStyle.secondary,emoji="🎉",custom_id="pay_promo")
    async def promo(self,i,b):
        try: await i.response.send_message(embed=make_promo_embed(),ephemeral=True)
        except: pass
class ReviewStarsView(discord.ui.View):
    def __init__(self,rep_num,produk,nominal):
        super().__init__(timeout=None);self.rep_num=rep_num;self.produk=produk;self.nominal=nominal
    @discord.ui.button(label="⭐ 5 - Sempurna!",style=discord.ButtonStyle.success,emoji="⭐",custom_id="rev_5")
    async def s5(self,i,b): await self.do_review(i,5)
    @discord.ui.button(label="⭐ 4 - Bagus",style=discord.ButtonStyle.primary,emoji="⭐",custom_id="rev_4")
    async def s4(self,i,b): await self.do_review(i,4)
    @discord.ui.button(label="⭐ 3 - Lumayan",style=discord.ButtonStyle.secondary,emoji="⭐",custom_id="rev_3")
    async def do3(self,i,b): await self.do_review(i,3)
    @discord.ui.button(label="⭐ 1-2 - Kurang",style=discord.ButtonStyle.danger,emoji="⭐",custom_id="rev_low")
    async def slow(self,i,b): await self.do_review(i,2)
    async def do_review(self,i,rating):
        try: review_data[i.user.id]={"rep":self.rep_num,"produk":self.produk,"nominal":self.nominal,"rating":rating};await i.response.send_modal(ReviewUlasanModal(rating))
        except Exception as e: log_error("REVIEW_STARS",e)
class ReviewUlasanModal(discord.ui.Modal,title="⭐ Kasih Ulasan Yuk!"):
    ulasan=discord.ui.TextInput(label="Ulasan Kamu",placeholder="Contoh: Fast banget, admin ramah, recommended!",required=True,max_length=200)
    async def on_submit(self,i):
        try:
            d=review_data.get(i.user.id)
            if not d: return await i.response.send_message("❌ Data review gak ketemu!",ephemeral=True)
            num=nxt(VOUCH_FILE);e=make_vouch_embed(num,i.user.mention,d["produk"],d["rating"],self.ulasan.value,CFG("shop_name"),f"#MIPI-{d['rep']}");ch=bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except: ch=None
            if ch: await ch.send(embed=e)
            await i.response.send_message(f"⭐ Makasih udah kasih rating {d['rating']} + ulasan! Vouch kamu udah ke-post! ❤️",ephemeral=True)
            try: await i.user.send(f"🎉 Makasih udah belanja di {CFG('shop_name')}! Ditunggu order berikutnya ya! 🔥")
            except: pass
            add_coins(i.user.id,50)
        except Exception as e: log_error("REVIEW_MODAL",e);await safe_send_interaction(i,content="❌ Error review!",ephemeral=True)
async def send_dm_review(user_id,rep_num,produk,nominal):
    try:
        if not CFG("dm_review_on"): return
        user=bot.get_user(user_id)
        if user is None:
            try: user=await bot.fetch_user(user_id)
            except: return
        e=discord.Embed(title=f"⭐ Pesanan Kamu Selesai! Kasih Rating Yuk!",description=f"Halo! Pesanan kamu **{produk} (Rp {nominal})** udah selesai! 🎉\n\nBantu kami dengan kasih rating + ulasan ya! Cuma 5 detik kok!\n\n⭐ **Klik bintang di bawah!**",color=PINK)
        if CFG("banner"): e.set_image(url=CFG("banner"))
        await user.send(embed=e,view=ReviewStarsView(rep_num,produk,nominal))
    except Exception as e: log_error("DM_REVIEW",e)
class TicketFormModal(discord.ui.Modal,title="Formulir Pemesanan Tiket"):
    jenis=discord.ui.TextInput(label="Jenis Produk",placeholder="Contoh: Nitro Boost",required=True,max_length=100);jumlah=discord.ui.TextInput(label="Jumlah Produk",placeholder="1",default="1",required=True,max_length=10);catatan=discord.ui.TextInput(label="Catatan Tambahan",placeholder="Tuliskan catatan tambahan jika ada...",required=False,style=discord.TextStyle.paragraph,max_length=1000)
    async def on_submit(self,i):
        try: await create_ticket_new(i,self.jenis.value,self.jumlah.value,self.catatan.value)
        except Exception as e: log_error("TICKET_MODAL",e);await safe_send_interaction(i,content="❌ Gagal bikin tiket!",ephemeral=True)
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Tiket",style=discord.ButtonStyle.secondary,emoji="🎫",custom_id="ticket_open_new")
    async def open_ticket(self,i,b):
        try: await i.response.send_modal(TicketFormModal())
        except Exception as e: log_error("TICKET_OPEN",e)
class DoneModal(discord.ui.Modal,title="✅ Pesanan Selesai - Reputation"):
    produk=discord.ui.TextInput(label="Produk",placeholder="Contoh: Payout (20Kx)",required=True,max_length=100);nominal=discord.ui.TextInput(label="Nominal",placeholder="Contoh: 2300000",required=True,max_length=50);link_foto=discord.ui.TextInput(label="Link Foto Bukti",placeholder="Paste link foto bukti disini",required=True,max_length=500)
    async def on_submit(self,i):
        try:
            data=ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!",ephemeral=True)
            raw=self.nominal.value.replace("Rp","").replace("rp","").replace(".","").replace(",","").replace(" ","").strip()
            try: nominal_str=f"{int(raw):,}".replace(",",".")
            except: nominal_str=self.nominal.value
            data["rep_produk"]=self.produk.value;data["rep_nominal"]=nominal_str;data["rep_link_foto"]=self.link_foto.value.strip();await i.response.send_message(f"✅ Produk: **{self.produk.value}**\n✅ Nominal: **{nominal_str}**\n✅ Link Foto: **Udah di isi!**\n\nLangsung kirim reputation + DM review ke buyer ya...",ephemeral=False);await send_reputation_and_close(i.channel,i.user,[],link_foto=data["rep_link_foto"])
        except Exception as e: log_error("DONE_MODAL",e);await safe_send_interaction(i,content="❌ Error done!",ephemeral=True)
async def send_reputation_and_close(channel,closer,attachments,link_foto=""):
    try:
        data=ticket_data.get(channel.id)
        if not data: return
        rep_num=nxt(REP_FILE);tgl=datetime.now().strftime("%m/%d/%y");e=make_rep_embed(rep_num,f"<@{data['user']}>",data.get("rep_produk",data['jenis']),data.get("rep_nominal","0"),tgl)
        if link_foto: e.set_image(url=link_foto)
        rep_ch=bot.get_channel(REPUTATION_CHANNEL_ID)
        if rep_ch is None:
            try: rep_ch=await bot.fetch_channel(REPUTATION_CHANNEL_ID)
            except: rep_ch=None
        if rep_ch: await rep_ch.send(embed=e)
        await send_dm_review(data['user'],rep_num,data.get("rep_produk",data['jenis']),data.get("rep_nominal","0"))
        add_order(data['user'],data.get("rep_produk",data['jenis']),parse_rp(data.get("rep_nominal","0")))
        d=get_level_data(data['user']);d["orders"]=d.get("orders",0)+1;d["total_spent"]=d.get("total_spent",0)+parse_rp(data.get("rep_nominal","0"));save_level_data(data['user'],d);add_coins(data['user'],100)
        now=datetime.now();dur=now-data["created"];jam=int(dur.total_seconds()//3600);menit=int((dur.total_seconds()%3600)//60);log_ch=bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch=await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch=None
        if log_ch:
            le=discord.Embed(title=f"🎫 LOG TIKET • #MIPI-{data['num']}",color=BLUE);le.add_field(name="🔹 Informasi Tiket",value="\u200b",inline=False);le.add_field(name="Pelanggan",value=f"<@{data['user']}>",inline=False);le.add_field(name="Ditutup Oleh",value=f"{closer.mention}",inline=False);le.add_field(name="Waktu Dibuat",value=data["created"].strftime("%B %d, %Y at %I:%M %p"),inline=False);le.add_field(name="Waktu Ditutup",value=now.strftime("%B %d, %Y at %I:%M %p"),inline=False);le.add_field(name="Durasi Layanan",value=f"`{jam} Jam {menit} Menit`",inline=False);le.add_field(name="➕ Detail Pesanan",value="\u200b",inline=False);le.add_field(name="Produk",value=f"`{data.get('rep_produk',data['jenis'])}`",inline=False);le.add_field(name="Jumlah",value=f"`{data['jumlah']}`",inline=False);le.add_field(name="Total Transaksi",value=f"`Rp {data.get('rep_nominal','0')}`",inline=False);le.add_field(name="Catatan",value=f"`{data['catatan'] or '-'}`",inline=False);await log_ch.send(embed=le)
        await channel.send(f"✅ Reputation **#{rep_num}** berhasil di kirim!\n⭐ Bot udah nge-DM buyer buat minta rating! +100 Coins!\n🔒 Tiket ditutup, menghapus channel dalam 5 detik...");await asyncio.sleep(5)
        try: await channel.delete()
        except: pass
    except Exception as e: log_error("SEND_REP_CLOSE",e)
async def close_ticket_logic(i,data):
    try:
        try:
            if not i.response.is_done(): await i.response.defer(ephemeral=True)
        except: pass
        now=datetime.now();dur=now-data["created"];jam=int(dur.total_seconds()//3600);menit=int((dur.total_seconds()%3600)//60);log_ch=bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch=await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch=None
        if log_ch:
            e=discord.Embed(title=f"🎫 LOG TIKET • #MIPI-{data['num']}",color=BLUE);e.add_field(name="🔹 Informasi Tiket",value="\u200b",inline=False);e.add_field(name="Pelanggan",value=f"<@{data['user']}>",inline=False);e.add_field(name="Ditutup Oleh",value=f"{i.user.mention}",inline=False);e.add_field(name="Waktu Dibuat",value=data["created"].strftime("%B %d, %Y at %I:%M %p"),inline=False);e.add_field(name="Waktu Ditutup",value=now.strftime("%B %d, %Y at %I:%M %p"),inline=False);e.add_field(name="Durasi Layanan",value=f"`{jam} Jam {menit} Menit`",inline=False);e.add_field(name="➕ Detail Pesanan",value="\u200b",inline=False);e.add_field(name="Produk",value=f"`{data['jenis']}`",inline=False);e.add_field(name="Jumlah",value=f"`{data['jumlah']}`",inline=False);e.add_field(name="Total Transaksi",value=f"`Rp 0`",inline=False);e.add_field(name="Catatan",value=f"`{data['catatan'] or '-'}`",inline=False);await log_ch.send(embed=e)
        await i.channel.send("🔒 Tiket ditutup, menghapus channel dalam 5 detik...");await asyncio.sleep(5)
        try: await i.channel.delete()
        except: pass
    except Exception as e: log_error("CLOSE_TICKET",e)
class TicketControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Tutup Tiket",style=discord.ButtonStyle.secondary,emoji="🔒",custom_id="ticket_close_new")
    async def close_ticket(self,i,b):
        try:
            data=ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!",ephemeral=True)
            await i.response.defer(ephemeral=True);await close_ticket_logic(i,data)
        except Exception as e: log_error("TICKET_CLOSE",e)
    @discord.ui.button(label="Klaim Tiket",style=discord.ButtonStyle.primary,emoji="🛡️",custom_id="ticket_claim_new")
    async def claim_ticket(self,i,b):
        try:
            data=ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!",ephemeral=True)
            if not is_admin_slash(i): return await i.response.send_message("❌ Admin only!",ephemeral=True)
            if data.get("claimed_by"): return await i.response.send_message(f"❌ Udah di klaim sama <@{data['claimed_by']}>!",ephemeral=True)
            data["claimed_by"]=i.user.id;b.label=f"Diklaim: {i.user.display_name}";b.disabled=True;await i.response.send_message(f"🛡️ Ticket di klaim oleh {i.user.mention}!",ephemeral=False)
            try: await i.message.edit(view=self)
            except: pass
        except Exception as e: log_error("CLAIM",e)
    @discord.ui.button(label="Done",style=discord.ButtonStyle.success,emoji="✅",custom_id="ticket_done_new")
    async def done_ticket(self,i,b):
        try:
            data=ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!",ephemeral=True)
            if not is_admin_slash(i): return await i.response.send_message("❌ Admin only!",ephemeral=True)
            await i.response.send_modal(DoneModal())
        except Exception as e: log_error("DONE_BTN",e)
    @discord.ui.button(label="Kirim Payment",style=discord.ButtonStyle.primary,emoji="💳",custom_id="ticket_pay")
    async def pay_btn(self,i,b):
        try: await i.response.send_message(embed=make_pay_embed(),view=PayView(),ephemeral=False)
        except Exception as e: log_error("TICKET_PAY",e)
    @discord.ui.button(label="Cek Stock",style=discord.ButtonStyle.secondary,emoji="📦",custom_id="ticket_stock")
    async def stock_btn(self,i,b):
        try: await i.response.send_message(embed=make_stock_embed(),ephemeral=True)
        except: pass
async def create_ticket_new(i,jenis,jumlah,catatan):
    try:
        if is_blacklisted(i.user.id): return await i.response.send_message("❌ Kamu di blacklist!",ephemeral=True)
        await i.response.defer(ephemeral=True);g=i.guild;cat=discord.utils.get(g.categories,name=CFG("ticket_category"))
        if not cat: cat=await g.create_category(CFG("ticket_category"))
        num=nxt(TICKET_FILE);ch=await g.create_text_channel(f"ticket-{num}",category=cat);await ch.set_permissions(g.default_role,view_channel=False);await ch.set_permissions(i.user,view_channel=True,send_messages=True,read_message_history=True)
        ticket_data[ch.id]={"num":num,"user":i.user.id,"jenis":jenis,"jumlah":jumlah,"catatan":catatan,"created":datetime.now(),"claimed_by":None}
        e=discord.Embed(title=f"{E('ticket')} Tiket #MIPI-{num} • {CFG('shop_name')}",description=f"Halo {i.user.mention}, staff kami akan segera melayani pesanan Anda.\n\n✨ **Jenis Produk:** `{jenis}`\n✨ **Jumlah Produk:** `{jumlah}`\n**Catatan Tambahan:**\n> {catatan if catatan else '-'}\n",color=PINK)
        if CFG("banner"): e.set_image(url=CFG("banner"))
        e.set_footer(text=f"Tiket ID: MIPI-{num} | Pembuat: {i.user.name}");e.timestamp=datetime.now();await ch.send(content=f"🔔 {i.user.mention} membuka tiket!",embed=e,view=TicketControlView());await i.followup.send(f"✅ Tiket kamu dibuat! {ch.mention}",ephemeral=True)
    except Exception as e: log_error("CREATE_TICKET",e);await safe_send_interaction(i,content="❌ Gagal bikin tiket!",ephemeral=True)
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d=load_pl();opts=[discord.SelectOption(label=v.get("title",k.upper())[:100],value=k,description="Klik buat liat harga") for k,v in d.items()];super().__init__(placeholder="Pilih Kategori Produk (Robux / Akun)",options=opts,custom_id="pl_select_v2")
    async def callback(self,i):
        try:
            d=load_pl()[self.values[0]];e=discord.Embed(title=f"{d.get('emoji','📁')} {d.get('title','')} • {CFG('shop_name')}",description=f"{d.get('items','')}\n\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*\n-# *• Fast & Aman • {CFG('shop_name')}*",color=DARK)
            if CFG("banner"): e.set_image(url=CFG("banner"))
            await i.response.send_message(embed=e,ephemeral=True)
        except Exception as e: log_error("PL_SELECT",e);await safe_send_interaction(i,content="❌ Gagal liat harga!",ephemeral=True)
def make_pricelist_layout():
    text=f"# 🏷️ DAFTAR HARGA ROBUX • {CFG('shop_name')}\n**Silakan pilih kategori produk pada menu dropdown di bawah:**\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar. • Rincian harga akan muncul secara privat.*";layout=discord.ui.LayoutView()
    try: container=discord.ui.Container(accent_color=DARK,spacing=discord.Spacing.small)
    except: container=discord.ui.Container(accent_color=DARK)
    container.add_item(discord.ui.TextDisplay(text))
    if CFG("banner"): container.add_item(discord.ui.MediaGallery(discord.MediaGalleryItem(media=CFG("banner"))))
    container.add_item(discord.ui.ActionRow(PricelistSelect()));layout.add_item(container);return layout
def make_pricelist_fallback():
    e=discord.Embed(title=f"🏷️ DAFTAR HARGA ROBUX • {CFG('shop_name')}",description="**Silakan pilih kategori produk pada menu dropdown di bawah:**\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*",color=DARK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
class PricelistFallbackView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None);self.add_item(PricelistSelect())
class GiveawayView(discord.ui.View):
    def __init__(self,gid): super().__init__(timeout=None);self.gid=gid
    @discord.ui.button(label="Ikut Giveaway 🎁",style=discord.ButtonStyle.success,emoji="🎁",custom_id="give_join")
    async def join(self,i,b):
        try:
            d=jload(GIVE_FILE,{});g=d.get(str(self.gid))
            if not g: return await i.response.send_message("❌ Giveaway gak ketemu!",ephemeral=True)
            if i.user.id in g["joined"]: return await i.response.send_message("❌ Udah join!",ephemeral=True)
            g["joined"].append(i.user.id);d[str(self.gid)]=g;jsave(GIVE_FILE,d);await i.response.send_message(f"🎉 Kamu join giveaway **{g['prize']}**! Total: `{len(g['joined'])}` orang!",ephemeral=True)
        except Exception as e: log_error("GIVE_JOIN",e)
class PollView(discord.ui.View):
    def __init__(self,pid): super().__init__(timeout=None);self.pid=pid
    @discord.ui.button(label="👍 Setuju",style=discord.ButtonStyle.success,emoji="👍",custom_id="poll_yes")
    async def yes(self,i,b):
        try: d=jload(POLL_FILE,{});p=d.get(str(self.pid))
        except Exception as e: log_error("POLL_YES",e);return
        else:
            if i.user.id in p["voted"]: return await i.response.send_message("❌ Udah vote!",ephemeral=True)
            p["yes"]+=1;p["voted"].append(i.user.id);d[str(self.pid)]=p;jsave(POLL_FILE,d);await i.response.send_message(f"👍 Vote setuju! Setuju: `{p['yes']}` | Tidak: `{p['no']}`",ephemeral=True)
    @discord.ui.button(label="👎 Tidak",style=discord.ButtonStyle.danger,emoji="👎",custom_id="poll_no")
    async def no(self,i,b):
        try: d=jload(POLL_FILE,{});p=d.get(str(self.pid))
        except Exception as e: log_error("POLL_NO",e);return
        else:
            if i.user.id in p["voted"]: return await i.response.send_message("❌ Udah vote!",ephemeral=True)
            p["no"]+=1;p["voted"].append(i.user.id);d[str(self.pid)]=p;jsave(POLL_FILE,d);await i.response.send_message(f"👎 Vote tidak! Setuju: `{p['yes']}` | Tidak: `{p['no']}`",ephemeral=True)
class CoinView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Claim Daily +100",style=discord.ButtonStyle.success,emoji="📅",custom_id="coin_daily")
    async def daily(self,i,b):
        try: await do_daily(i)
        except Exception as e: log_error("COIN_DAILY",e)
    @discord.ui.button(label="Cek Coins",style=discord.ButtonStyle.primary,emoji="🪙",custom_id="coin_check")
    async def check(self,i,b):
        try: await i.response.send_message(f"🪙 Coins kamu: `{get_coins(i.user.id)}`",ephemeral=True)
        except: pass
    @discord.ui.button(label="Leaderboard Coins",style=discord.ButtonStyle.secondary,emoji="🏆",custom_id="coin_lb")
    async def lb(self,i,b):
        try:
            d=jload(LEVEL_FILE,{});sorted_users=sorted(d.items(),key=lambda x: x[1].get("coins",0),reverse=True)[:5];txt="\n".join([f"**#{idx+1}** <@{uid}> - `{data.get('coins',0)}` coins" for idx,(uid,data) in enumerate(sorted_users)]);await i.response.send_message(embed=discord.Embed(title="🏆 TOP COINS",description=txt or "Belum ada data!",color=GOLD),ephemeral=True)
        except Exception as e: log_error("COIN_LB",e)
class ShopView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Beli Role VIP - 1000 Coins",style=discord.ButtonStyle.primary,emoji="👑",custom_id="shop_vip")
    async def vip(self,i,b):
        try:
            if sub_coins(i.user.id,1000): await i.response.send_message("✅ VIP dibeli! Hubungi admin buat dikasih role!",ephemeral=True)
            else: await i.response.send_message("❌ Coins kurang! Butuh 1000 coins!",ephemeral=True)
        except Exception as e: log_error("SHOP_VIP",e)
    @discord.ui.button(label="Beli Promo 10% - 500 Coins",style=discord.ButtonStyle.success,emoji="🎉",custom_id="shop_promo")
    async def promo(self,i,b):
        try:
            if sub_coins(i.user.id,500): await i.response.send_message("✅ Promo 10% dibeli! Kode: `MIPI10`",ephemeral=True)
            else: await i.response.send_message("❌ Coins kurang!",ephemeral=True)
        except Exception as e: log_error("SHOP_PROMO",e)
    @discord.ui.button(label="Beli XP Boost - 200 Coins",style=discord.ButtonStyle.secondary,emoji="📈",custom_id="shop_xp")
    async def xp(self,i,b):
        try:
            if sub_coins(i.user.id,200): add_xp(i.user.id,100);await i.response.send_message("✅ +100 XP!",ephemeral=True)
            else: await i.response.send_message("❌ Coins kurang!",ephemeral=True)
        except Exception as e: log_error("SHOP_XP",e)
def make_mega_panel_embed():
    c=load_cfg();p=load_pay();return discord.Embed(title=f"⚙️ PANEL PENGATURAN MEGA • {c['shop_name']}",description=f"Halo Raf! 👑\nSemua pengaturan ada di sini! Tinggal klik!\n\n**📊 STATUS:**\n🖼️ Banner: `ON` | 👋 Welcome: `{'ON' if c['welcome_on'] else 'OFF'}`\n📩 DM Promo: `{'ON' if c['dm_promo_on'] else 'OFF'}` | ⭐ DM Review: `{'ON' if c['dm_review_on'] else 'OFF'}`\n🏪 Toko: `{c['shop_name']}` | 💳 DANA: `{p['dana']}`\n\n👇 **Pilih yang mau diatur:**",color=PINK)
class MegaPanelView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Edit Harga",style=discord.ButtonStyle.primary,emoji="✏️",custom_id="mega_edit_harga")
    async def b1(self,i,b):
        try: await i.response.send_modal(EditHargaModal())
        except Exception as e: log_error("MEGA1",e)
    @discord.ui.button(label="Tambah Jualan",style=discord.ButtonStyle.success,emoji="➕",custom_id="mega_tambah")
    async def b2(self,i,b):
        try: await i.response.send_modal(TambahJualanModal())
        except Exception as e: log_error("MEGA2",e)
    @discord.ui.button(label="Tambah Kategori",style=discord.ButtonStyle.primary,emoji="📁",custom_id="mega_kategori")
    async def b3(self,i,b):
        try: await i.response.send_modal(TambahKategoriModal())
        except Exception as e: log_error("MEGA3",e)
    @discord.ui.button(label="Hapus Kategori",style=discord.ButtonStyle.danger,emoji="🗑️",custom_id="mega_hapus_kat")
    async def b4(self,i,b):
        try: await i.response.send_modal(HapusKategoriModal())
        except Exception as e: log_error("MEGA4",e)
    @discord.ui.button(label="Reset Pricelist",style=discord.ButtonStyle.danger,emoji="🔄",custom_id="mega_reset_pl")
    async def b5(self,i,b):
        try: json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);await i.response.send_message("✅ Pricelist di reset!",ephemeral=True)
        except Exception as e: log_error("MEGA5",e)
    @discord.ui.button(label="Ganti Banner",style=discord.ButtonStyle.secondary,emoji="🖼️",custom_id="mega_banner")
    async def b6(self,i,b):
        try: await i.response.send_modal(GantiBannerModal())
        except Exception as e: log_error("MEGA6",e)
    @discord.ui.button(label="Ganti Nama Toko",style=discord.ButtonStyle.secondary,emoji="🏪",custom_id="mega_nama")
    async def b7(self,i,b):
        try: await i.response.send_modal(GantiNamaTokoModal())
        except Exception as e: log_error("MEGA7",e)
    @discord.ui.button(label="Ganti Emoji Sistem",style=discord.ButtonStyle.secondary,emoji="😍",custom_id="mega_emoji_sys")
    async def b8(self,i,b):
        try: await i.response.send_modal(GantiEmojiSistemModal("ticket","Ticket"))
        except Exception as e: log_error("MEGA8",e)
    @discord.ui.button(label="Ganti Emoji Kategori",style=discord.ButtonStyle.secondary,emoji="😍",custom_id="mega_emoji_kat")
    async def b9(self,i,b):
        try: await i.response.send_modal(GantiEmojiKategoriModal())
        except Exception as e: log_error("MEGA9",e)
    @discord.ui.button(label="Lihat Semua Emoji",style=discord.ButtonStyle.secondary,emoji="👀",custom_id="mega_lihat_emoji")
    async def b10(self,i,b):
        try: d=load_emoji();txt="\n".join([f"{v} = `{k}`" for k,v in d.items()]);await i.response.send_message(embed=discord.Embed(title="👀 Semua Emoji",description=txt,color=PINK),ephemeral=True)
        except Exception as e: log_error("MEGA10",e)
    @discord.ui.button(label="Toggle Welcome",style=discord.ButtonStyle.primary,emoji="👋",custom_id="mega_welcome")
    async def b11(self,i,b):
        try: c=load_cfg();c["welcome_on"]=not c["welcome_on"];save_cfg(c);await i.response.send_message(f"👋 Welcome: **{'ON' if c['welcome_on'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA11",e)
    @discord.ui.button(label="Toggle DM Promo",style=discord.ButtonStyle.primary,emoji="📩",custom_id="mega_dm_promo")
    async def b12(self,i,b):
        try: c=load_cfg();c["dm_promo_on"]=not c["dm_promo_on"];save_cfg(c);await i.response.send_message(f"📩 DM Promo: **{'ON' if c['dm_promo_on'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA12",e)
    @discord.ui.button(label="Toggle DM Review",style=discord.ButtonStyle.primary,emoji="⭐",custom_id="mega_dm_review")
    async def b13(self,i,b):
        try: c=load_cfg();c["dm_review_on"]=not c["dm_review_on"];save_cfg(c);await i.response.send_message(f"⭐ DM Review: **{'ON' if c['dm_review_on'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA13",e)
    @discord.ui.button(label="Kirim Pricelist",style=discord.ButtonStyle.success,emoji="🏷️",custom_id="mega_kirim_pl")
    async def b14(self,i,b):
        try: await i.response.send_message("✅ Pricelist dikirim!",ephemeral=True);await i.channel.send(view=make_pricelist_layout())
        except Exception as e: log_error("MEGA14",e)
    @discord.ui.button(label="Kirim Ticket Panel",style=discord.ButtonStyle.success,emoji="🎫",custom_id="mega_kirim_ticket")
    async def b15(self,i,b):
        try: await i.response.send_message("✅ Ticket panel dikirim!",ephemeral=True);await i.channel.send(embed=make_ticket_panel(),view=TicketView())
        except Exception as e: log_error("MEGA15",e)
    @discord.ui.button(label="Kirim Welcome Test",style=discord.ButtonStyle.success,emoji="👋",custom_id="mega_welcome_test")
    async def b16(self,i,b):
        try: await i.response.send_message("✅ Welcome test dikirim!",ephemeral=True);await i.channel.send(embed=make_welcome_embed(i.user),view=WelcomeView())
        except Exception as e: log_error("MEGA16",e)
    @discord.ui.button(label="Kirim Top Sultan",style=discord.ButtonStyle.secondary,emoji="👑",custom_id="mega_topsultan")
    async def b17(self,i,b):
        try: await i.response.send_message("✅ Top Sultan dikirim!",ephemeral=True);await i.channel.send(embed=make_topsultan_embed())
        except Exception as e: log_error("MEGA17",e)
    @discord.ui.button(label="Buat Vouch Manual",style=discord.ButtonStyle.secondary,emoji="📌",custom_id="mega_vouch")
    async def b18(self,i,b):
        try: await i.response.send_modal(VouchManualModal())
        except Exception as e: log_error("MEGA18",e)
    @discord.ui.button(label="Test DM Review",style=discord.ButtonStyle.secondary,emoji="⭐",custom_id="mega_test_dm")
    async def b19(self,i,b):
        try: await send_dm_review(i.user.id,999,"Test Produk","100000");await i.response.send_message("✅ DM Review test dikirim ke DM lu!",ephemeral=True)
        except Exception as e: log_error("MEGA19",e)
    @discord.ui.button(label="Lihat Statistik",style=discord.ButtonStyle.primary,emoji="📊",custom_id="mega_stat")
    async def b20(self,i,b):
        try: await i.response.send_message(f"📊 **Statistik {CFG('shop_name')}**\n🎫 Total Tiket: `{cnt(TICKET_FILE)}`\n📌 Total Vouch: `{cnt(VOUCH_FILE)}`\n⭐ Total Reputation: `{cnt(REP_FILE)}`\n👥 Member: `{i.guild.member_count}`",ephemeral=True)
        except Exception as e: log_error("MEGA20",e)
    @discord.ui.button(label="Ganti Teks Welcome",style=discord.ButtonStyle.secondary,emoji="✏️",custom_id="mega_welcome_text")
    async def b21(self,i,b):
        try: await i.response.send_modal(GantiWelcomeModal())
        except Exception as e: log_error("MEGA21",e)
    @discord.ui.button(label="Ganti Teks Promo",style=discord.ButtonStyle.secondary,emoji="✏️",custom_id="mega_promo_text")
    async def b22(self,i,b):
        try: await i.response.send_modal(GantiPromoModal())
        except Exception as e: log_error("MEGA22",e)
    @discord.ui.button(label="Reset Config",style=discord.ButtonStyle.danger,emoji="⚠️",custom_id="mega_reset_cfg")
    async def b23(self,i,b):
        try: json.dump(CFG_DEFAULT,open(CFG_FILE,"w"),indent=2);await i.response.send_message("✅ Config di reset!",ephemeral=True)
        except Exception as e: log_error("MEGA23",e)
    @discord.ui.button(label="Ganti DANA",style=discord.ButtonStyle.primary,emoji="💙",custom_id="mega_dana")
    async def b24(self,i,b):
        try: await i.response.send_modal(GantiPayModal("dana","DANA"))
        except Exception as e: log_error("MEGA24",e)
    @discord.ui.button(label="Ganti OVO",style=discord.ButtonStyle.primary,emoji="💜",custom_id="mega_ovo")
    async def b25(self,i,b):
        try: await i.response.send_modal(GantiPayModal("ovo","OVO"))
        except Exception as e: log_error("MEGA25",e)
    @discord.ui.button(label="Ganti GOPAY",style=discord.ButtonStyle.success,emoji="💚",custom_id="mega_gopay")
    async def b26(self,i,b):
        try: await i.response.send_modal(GantiPayModal("gopay","GOPAY"))
        except Exception as e: log_error("MEGA26",e)
    @discord.ui.button(label="Ganti QRIS",style=discord.ButtonStyle.success,emoji="📱",custom_id="mega_qris")
    async def b27(self,i,b):
        try: await i.response.send_modal(GantiPayModal("qris_url","QRIS Link Gambar"))
        except Exception as e: log_error("MEGA27",e)
    @discord.ui.button(label="Ganti Bank",style=discord.ButtonStyle.secondary,emoji="🏦",custom_id="mega_bank")
    async def b28(self,i,b):
        try: await i.response.send_modal(GantiPayModal("bank","Bank"))
        except Exception as e: log_error("MEGA28",e)
    @discord.ui.button(label="Kirim Pay Panel",style=discord.ButtonStyle.success,emoji="💳",custom_id="mega_kirim_pay")
    async def b29(self,i,b):
        try: await i.response.send_message("✅ Pay panel dikirim!",ephemeral=True);await i.channel.send(embed=make_pay_embed(),view=PayView())
        except Exception as e: log_error("MEGA29",e)
    @discord.ui.button(label="Kirim Cara Order",style=discord.ButtonStyle.success,emoji="🛒",custom_id="mega_kirim_order")
    async def b30(self,i,b):
        try: await i.response.send_message("✅ Cara order dikirim!",ephemeral=True);await i.channel.send(embed=make_order_embed(),view=WelcomeView())
        except Exception as e: log_error("MEGA30",e)
    @discord.ui.button(label="Tambah Stock",style=discord.ButtonStyle.primary,emoji="📦",custom_id="mega_addstock")
    async def b31(self,i,b):
        try: await i.response.send_modal(AddStockModal())
        except Exception as e: log_error("MEGA31",e)
    @discord.ui.button(label="Tambah Promo",style=discord.ButtonStyle.success,emoji="🎉",custom_id="mega_addpromo")
    async def b32(self,i,b):
        try: await i.response.send_modal(AddPromoModal())
        except Exception as e: log_error("MEGA32",e)
    @discord.ui.button(label="Buat Giveaway",style=discord.ButtonStyle.success,emoji="🎁",custom_id="mega_give")
    async def b33(self,i,b):
        try: await i.response.send_modal(GiveawayModal())
        except Exception as e: log_error("MEGA33",e)
    @discord.ui.button(label="Buat Poll",style=discord.ButtonStyle.secondary,emoji="📊",custom_id="mega_poll")
    async def b34(self,i,b):
        try: await i.response.send_modal(PollModal())
        except Exception as e: log_error("MEGA34",e)
    @discord.ui.button(label="Maintenance ON/OFF",style=discord.ButtonStyle.danger,emoji="🛠️",custom_id="mega_maint")
    async def b35(self,i,b):
        try: c=load_cfg();c["maintenance"]=not c.get("maintenance",False);save_cfg(c);await i.response.send_message(f"🛠️ Maintenance: **{'ON' if c['maintenance'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA35",e)
    @discord.ui.button(label="Broadcast Promo",style=discord.ButtonStyle.primary,emoji="📢",custom_id="mega_broadcast")
    async def b36(self,i,b):
        try: await i.response.send_modal(BroadcastModal())
        except Exception as e: log_error("MEGA36",e)
    @discord.ui.button(label="Blacklist User",style=discord.ButtonStyle.danger,emoji="🚫",custom_id="mega_blacklist")
    async def b37(self,i,b):
        try: await i.response.send_modal(BlacklistModal())
        except Exception as e: log_error("MEGA37",e)
    @discord.ui.button(label="Warn User",style=discord.ButtonStyle.danger,emoji="⚠️",custom_id="mega_warn")
    async def b38(self,i,b):
        try: await i.response.send_modal(WarnModal())
        except Exception as e: log_error("MEGA38",e)
    @discord.ui.button(label="Kasih Coins",style=discord.ButtonStyle.success,emoji="🪙",custom_id="mega_coins")
    async def b39(self,i,b):
        try: await i.response.send_modal(GiveCoinsModal())
        except Exception as e: log_error("MEGA39",e)
    @discord.ui.button(label="Buat Event",style=discord.ButtonStyle.primary,emoji="🎪",custom_id="mega_event")
    async def b40(self,i,b):
        try: await i.response.send_modal(EventModal())
        except Exception as e: log_error("MEGA40",e)
class EditHargaModal(discord.ui.Modal,title="✏️ Edit Harga"):
    kategori=discord.ui.TextInput(label="Kategori",placeholder="vilog / send / payout / dll",required=True);nama=discord.ui.TextInput(label="Nama Item",placeholder="Contoh: 100 Robux",required=True);harga=discord.ui.TextInput(label="Harga Baru",placeholder="Contoh: Rp 14.000",required=True)
    async def on_submit(self,i):
        try:
            d=load_pl();k=self.kategori.value.lower()
            if k in d: d[k]["items"]="\n".join([f"• {self.nama.value} - {self.harga.value}" if self.nama.value.lower() in l.lower() else l for l in d[k].get("items","").split("\n")]);save_pl(d);await i.response.send_message(f"✅ {self.nama.value} di {k} jadi {self.harga.value}!",ephemeral=True)
            else: await i.response.send_message("❌ Kategori gak ketemu!",ephemeral=True)
        except Exception as e: log_error("EDIT_HARGA",e)
class TambahJualanModal(discord.ui.Modal,title="➕ Tambah Jualan"):
    kategori=discord.ui.TextInput(label="Kategori",placeholder="vilog / send / dll",required=True);nama=discord.ui.TextInput(label="Nama Barang",placeholder="Contoh: 2000 Robux",required=True);harga=discord.ui.TextInput(label="Harga",placeholder="Contoh: Rp 260.000",required=True)
    async def on_submit(self,i):
        try: d=load_pl();k=self.kategori.value.lower()
        except Exception as e: log_error("TAMBAH",e)
        else:
            if k in d: d[k]["items"]=d[k].get("items","")+f"\n• {self.nama.value} - {self.harga.value}";save_pl(d);await i.response.send_message(f"✅ Tambah {self.nama.value} - {self.harga.value} ke {k}!",ephemeral=True)
class TambahKategoriModal(discord.ui.Modal,title="📁 Tambah Kategori Baru"):
    nama=discord.ui.TextInput(label="Nama Kategori (huruf kecil, tanpa spasi)",placeholder="Contoh: akun",required=True);emoji=discord.ui.TextInput(label="Emoji Nitro",placeholder="Paste <:mipi:123456789>",required=True);judul=discord.ui.TextInput(label="Judul Tampil",placeholder="Contoh: AKUN ROBLOX",required=True)
    async def on_submit(self,i):
        try: d=load_pl();k=self.nama.value.lower().replace(" ","_");d[k]={"title":self.judul.value,"emoji":self.emoji.value,"items":"• Barang baru - Rp 0"};save_pl(d);await i.response.send_message(f"✅ Kategori {self.judul.value} berhasil dibuat!",ephemeral=True)
        except Exception as e: log_error("TAMBAH_KAT",e)
class HapusKategoriModal(discord.ui.Modal,title="🗑️ Hapus Kategori"):
    kategori=discord.ui.TextInput(label="Kategori yang mau dihapus",placeholder="Contoh: vilog",required=True)
    async def on_submit(self,i):
        try: d=load_pl();k=self.kategori.value.lower()
        except Exception as e: log_error("HAPUS_KAT",e)
        else:
            if k in d: del d[k];save_pl(d);await i.response.send_message(f"✅ Kategori {k} dihapus!",ephemeral=True)
            else: await i.response.send_message("❌ Kategori gak ketemu!",ephemeral=True)
class GantiBannerModal(discord.ui.Modal,title="🖼️ Ganti Banner"):
    link=discord.ui.TextInput(label="Link Banner Baru",placeholder="Paste link gambar disini",required=True,max_length=500)
    async def on_submit(self,i):
        try: c=load_cfg();c["banner"]=self.link.value.strip();save_cfg(c);await i.response.send_message("✅ Banner diganti!",ephemeral=True)
        except Exception as e: log_error("BANNER",e)
class GantiNamaTokoModal(discord.ui.Modal,title="🏪 Ganti Nama Toko"):
    nama=discord.ui.TextInput(label="Nama Toko Baru",placeholder="Contoh: MIPI STORE",required=True)
    async def on_submit(self,i):
        try: c=load_cfg();c["shop_name"]=self.nama.value.strip();save_cfg(c);await i.response.send_message(f"✅ Nama toko jadi {self.nama.value}!",ephemeral=True)
        except Exception as e: log_error("NAMA_TOKO",e)
class GantiWelcomeModal(discord.ui.Modal,title="👋 Ganti Teks Welcome"):
    teks=discord.ui.TextInput(label="Teks Welcome Baru",placeholder="Contoh: Selamat Datang di MIPI STORE!",required=True)
    async def on_submit(self,i):
        try: c=load_cfg();c["welcome_text"]=self.teks.value;save_cfg(c);await i.response.send_message("✅ Teks welcome diganti!",ephemeral=True)
        except Exception as e: log_error("WELCOME_TXT",e)
class GantiPromoModal(discord.ui.Modal,title="📩 Ganti Teks Promo DM"):
    teks=discord.ui.TextInput(label="Teks Promo Baru",placeholder="Contoh: Lagi cari Robux murah?",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: c=load_cfg();c["promo_text"]=self.teks.value;save_cfg(c);await i.response.send_message("✅ Teks promo diganti!",ephemeral=True)
        except Exception as e: log_error("PROMO_TXT",e)
class GantiEmojiSistemModal(discord.ui.Modal,title="😍 Ganti Emoji Sistem"):
    def __init__(self,key:str,label:str):
        super().__init__();self.key=key;self.emoji_input=discord.ui.TextInput(label=f"Emoji Baru Buat {label}",placeholder="Paste <:mipi:123456789>",required=True);self.add_item(self.emoji_input)
    async def on_submit(self,i):
        try: d=load_emoji();d[self.key]=self.emoji_input.value.strip();save_emoji(d);await i.response.send_message(f"✅ Emoji {self.key} diganti!",ephemeral=True)
        except Exception as e: log_error("EMOJI_SYS",e)
class GantiEmojiKategoriModal(discord.ui.Modal,title="😍 Ganti Emoji Kategori"):
    kategori=discord.ui.TextInput(label="Kategori",placeholder="vilog / send / dll",required=True);emoji=discord.ui.TextInput(label="Emoji Nitro Baru",placeholder="Paste <:mipi:123456789>",required=True)
    async def on_submit(self,i):
        try: d=load_pl();k=self.kategori.value.lower()
        except Exception as e: log_error("EMOJI_KAT",e)
        else:
            if k in d: d[k]["emoji"]=self.emoji.value;save_pl(d);await i.response.send_message(f"✅ Emoji {k} diganti!",ephemeral=True)
            else: await i.response.send_message("❌ Kategori gak ketemu!",ephemeral=True)
class GantiPayModal(discord.ui.Modal,title="💳 Ganti Pembayaran"):
    def __init__(self,key:str,label:str):
        super().__init__();self.key=key;self.val=discord.ui.TextInput(label=f"{label} Baru",placeholder="Isi nomor / link baru",required=True,max_length=500);self.add_item(self.val)
    async def on_submit(self,i):
        try: d=load_pay();d[self.key]=self.val.value.strip();save_pay(d);await i.response.send_message(f"✅ {self.key} diganti jadi {self.val.value}!",ephemeral=True)
        except Exception as e: log_error("PAY_MODAL",e)
class VouchManualModal(discord.ui.Modal,title="📌 Buat Vouch Manual"):
    buyer=discord.ui.TextInput(label="ID Buyer (angka)",placeholder="Contoh: 123456789012345678",required=True);produk=discord.ui.TextInput(label="Produk",placeholder="Contoh: Payout (20Kx)",required=True);rating=discord.ui.TextInput(label="Rating 1-5",placeholder="5",default="5",required=True);ulasan=discord.ui.TextInput(label="Ulasan",placeholder="Fast & Aman",required=True)
    async def on_submit(self,i):
        try:
            try: r=max(1,min(5,int(self.rating.value)))
            except: r=5
            num=nxt(VOUCH_FILE);e=make_vouch_embed(num,f"<@{self.buyer.value}>",self.produk.value,r,self.ulasan.value,CFG("shop_name"),f"#MIPI-{num}");ch=bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except: ch=None
            if ch: await ch.send(embed=e);await i.response.send_message("✅ Vouch berhasil dibuat!",ephemeral=True)
            else: await i.response.send_message("❌ Channel vouch gak ketemu!",ephemeral=True)
        except Exception as e: log_error("VOUCH_MANUAL",e)
class RateModal(discord.ui.Modal,title="⭐ Kasih Rating & Ulasan"):
    produk=discord.ui.TextInput(label="Produk Yang Dibeli",placeholder="Contoh: Payout (20Kx)",required=True);rating=discord.ui.TextInput(label="Rating 1-5",placeholder="5",default="5",required=True);ulasan=discord.ui.TextInput(label="Ulasan Kamu",placeholder="Fast banget!",required=True)
    async def on_submit(self,i):
        try:
            try: r=max(1,min(5,int(self.rating.value)))
            except: r=5
            num=nxt(VOUCH_FILE);e=make_vouch_embed(num,i.user.mention,self.produk.value,r,self.ulasan.value,CFG("shop_name"),f"#MIPI-{num}");ch=bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except: ch=None
            if ch: await ch.send(embed=e);await i.response.send_message(f"⭐ Makasih udah rate {r}! Vouch kamu udah ke-post!",ephemeral=True)
        except Exception as e: log_error("RATE_MODAL",e)
class AddStockModal(discord.ui.Modal,title="📦 Tambah Stock"):
    kategori=discord.ui.TextInput(label="Kategori",placeholder="vilog / send / dll",required=True);jumlah=discord.ui.TextInput(label="Jumlah Stock",placeholder="Contoh: 1000",required=True)
    async def on_submit(self,i):
        try: n=int(self.jumlah.value);total=add_stock(self.kategori.value.lower(),n);await i.response.send_message(f"✅ Stock {self.kategori.value} sekarang `{total}`!",ephemeral=True)
        except Exception as e: log_error("ADDSTOCK",e)
class AddPromoModal(discord.ui.Modal,title="🎉 Tambah Promo"):
    code=discord.ui.TextInput(label="Kode Promo",placeholder="Contoh: GACOR20",required=True);disc=discord.ui.TextInput(label="Diskon %",placeholder="Contoh: 20",required=True);desc=discord.ui.TextInput(label="Deskripsi",placeholder="Diskon 20% All Item",required=True)
    async def on_submit(self,i):
        try: d=load_promo();d.append({"code":self.code.value.upper(),"disc":int(self.disc.value),"desc":self.desc.value,"active":True});save_promo(d);await i.response.send_message(f"✅ Promo {self.code.value} dibuat!",ephemeral=True)
        except Exception as e: log_error("ADDPROMO",e)
class GiveawayModal(discord.ui.Modal,title="🎁 Buat Giveaway"):
    prize=discord.ui.TextInput(label="Hadiah",placeholder="Contoh: 100 Robux",required=True);menit=discord.ui.TextInput(label="Durasi Menit",placeholder="Contoh: 60",default="60",required=True)
    async def on_submit(self,i):
        try:
            gid=nxt(GIVE_FILE);d=jload(GIVE_FILE,{});d[str(gid)]={"prize":self.prize.value,"host":str(i.user.id),"joined":[],"time":now_str(),"menit":int(self.menit.value)};jsave(GIVE_FILE,d);await i.response.send_message(f"✅ Giveaway dibuat! ID: `{gid}`",ephemeral=True);await i.channel.send(embed=discord.Embed(title=f"🎁 GIVEAWAY • {self.prize.value}",description=f"Host: {i.user.mention}\nDurasi: {self.menit.value} menit\n\nKlik tombol di bawah buat ikut!",color=GOLD),view=GiveawayView(gid))
        except Exception as e: log_error("GIVE_MODAL",e)
class PollModal(discord.ui.Modal,title="📊 Buat Poll"):
    pertanyaan=discord.ui.TextInput(label="Pertanyaan",placeholder="Contoh: Suka Robux Send?",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: pid=nxt(POLL_FILE);d=jload(POLL_FILE,{});d[str(pid)]={"q":self.pertanyaan.value,"yes":0,"no":0,"voted":[]};jsave(POLL_FILE,d);await i.response.send_message("✅ Poll dibuat!",ephemeral=True);await i.channel.send(embed=discord.Embed(title="📊 POLL",description=self.pertanyaan.value,color=BLUE),view=PollView(pid))
        except Exception as e: log_error("POLL_MODAL",e)
class BroadcastModal(discord.ui.Modal,title="📢 Broadcast"):
    pesan=discord.ui.TextInput(label="Pesan Broadcast",placeholder="Contoh: Promo hari ini!",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: await i.response.send_message("✅ Broadcast dikirim ke channel ini!",ephemeral=True);await i.channel.send(embed=discord.Embed(title=f"📢 PENGUMUMAN • {CFG('shop_name')}",description=self.pesan.value,color=GOLD))
        except Exception as e: log_error("BROADCAST",e)
class BlacklistModal(discord.ui.Modal,title="🚫 Blacklist User"):
    uid=discord.ui.TextInput(label="ID User",placeholder="123456789012345678",required=True);alasan=discord.ui.TextInput(label="Alasan",placeholder="Penipu",required=True)
    async def on_submit(self,i):
        try: add_blacklist(self.uid.value);await i.response.send_message(f"✅ <@{self.uid.value}> di blacklist! Alasan: {self.alasan.value}",ephemeral=True)
        except Exception as e: log_error("BLACKLIST",e)
class WarnModal(discord.ui.Modal,title="⚠️ Warn User"):
    uid=discord.ui.TextInput(label="ID User",placeholder="123456789012345678",required=True);alasan=discord.ui.TextInput(label="Alasan Warn",placeholder="Spam",required=True)
    async def on_submit(self,i):
        try: n=add_warn(self.uid.value,self.alasan.value,str(i.user.id));await i.response.send_message(f"✅ <@{self.uid.value}> di warn! Total warn: `{n}`",ephemeral=True)
        except Exception as e: log_error("WARN_MODAL",e)
class GiveCoinsModal(discord.ui.Modal,title="🪙 Kasih Coins"):
    uid=discord.ui.TextInput(label="ID User",placeholder="123456789012345678",required=True);jumlah=discord.ui.TextInput(label="Jumlah Coins",placeholder="100",required=True)
    async def on_submit(self,i):
        try: total=add_coins(int(self.uid.value),int(self.jumlah.value));await i.response.send_message(f"✅ Coins <@{self.uid.value}> sekarang `{total}`!",ephemeral=True)
        except Exception as e: log_error("GIVECOINS",e)
class EventModal(discord.ui.Modal,title="🎪 Buat Event"):
    nama=discord.ui.TextInput(label="Nama Event",placeholder="Contoh: Event Gajian",required=True);hadiah=discord.ui.TextInput(label="Hadiah",placeholder="1000 Robux",required=True)
    async def on_submit(self,i):
        try: d=jload(EVENT_FILE,[]);d.append({"nama":self.nama.value,"hadiah":self.hadiah.value,"host":str(i.user.id),"time":now_str()});jsave(EVENT_FILE,d);await i.response.send_message(f"✅ Event {self.nama.value} dibuat!",ephemeral=True);await i.channel.send(embed=discord.Embed(title=f"🎪 EVENT • {self.nama.value}",description=f"Hadiah: **{self.hadiah.value}**\nHost: {i.user.mention}\n\nIkutan yuk!",color=PURPLE))
        except Exception as e: log_error("EVENT_MODAL",e)
class SuggestModal(discord.ui.Modal,title="💡 Kasih Saran"):
    saran=discord.ui.TextInput(label="Saran Kamu",placeholder="Tulis saran...",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: n=add_suggest(i.user.id,self.saran.value);await i.response.send_message(f"✅ Saran #{n} dikirim! Makasih!",ephemeral=True)
        except Exception as e: log_error("SUGGEST",e)
class ReportModal(discord.ui.Modal,title="🚨 Laporkan User"):
    target=discord.ui.TextInput(label="ID User Yang Dilaporkan",placeholder="123456789012345678",required=True);alasan=discord.ui.TextInput(label="Alasan",placeholder="Penipu",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: n=add_report(i.user.id,self.target.value,self.alasan.value);await i.response.send_message(f"✅ Laporan #{n} dikirim ke admin!",ephemeral=True)
        except Exception as e: log_error("REPORT",e)
class FeedbackModal(discord.ui.Modal,title="💬 Feedback"):
    rating=discord.ui.TextInput(label="Rating 1-5",placeholder="5",default="5",required=True);text=discord.ui.TextInput(label="Feedback",placeholder="Bot nya bagus!",required=True,style=discord.TextStyle.paragraph)
    async def on_submit(self,i):
        try: n=add_feedback(i.user.id,int(self.rating.value),self.text.value);await i.response.send_message(f"✅ Feedback #{n} dikirim! Makasih!",ephemeral=True)
        except Exception as e: log_error("FEEDBACK",e)
class ReminderModal(discord.ui.Modal,title="⏰ Buat Reminder"):
    pesan=discord.ui.TextInput(label="Pesan Reminder",placeholder="Beli Robux",required=True);menit=discord.ui.TextInput(label="Berapa Menit Lagi?",placeholder="10",default="10",required=True)
    async def on_submit(self,i):
        try:
            await i.response.send_message(f"✅ Reminder di set {self.menit.value} menit lagi!",ephemeral=True)
            async def _rem():
                await asyncio.sleep(int(self.menit.value)*60)
                try: await i.user.send(f"⏰ Reminder: {self.pesan.value}")
                except: pass
            asyncio.create_task(_rem())
        except Exception as e: log_error("REMINDER",e)
class CalculatorModal(discord.ui.Modal,title="🧮 Kalkulator Harga"):
    harga=discord.ui.TextInput(label="Harga Awal",placeholder="Contoh: 100000",required=True);disc=discord.ui.TextInput(label="Diskon %",placeholder="Contoh: 10",default="0",required=True)
    async def on_submit(self,i):
        try: base=parse_rp(self.harga.value);d=int(self.disc.value);final=calc_price(base,d);await i.response.send_message(f"🧮 Harga awal: `{format_rp(base)}`\nDiskon: `{d}%`\n**Harga akhir: `{format_rp(final)}`**\nHemat: `{format_rp(base-final)}`",ephemeral=True)
        except Exception as e: log_error("CALC",e)
class AfkModal(discord.ui.Modal,title="💤 Set AFK"):
    alasan=discord.ui.TextInput(label="Alasan AFK",placeholder="Lagi makan",required=True)
    async def on_submit(self,i):
        try: set_afk(i.user.id,self.alasan.value);await i.response.send_message(f"💤 AFK di set: {self.alasan.value}",ephemeral=True)
        except Exception as e: log_error("AFK",e)
class QuestModal(discord.ui.Modal,title="🎯 Buat Quest"):
    nama=discord.ui.TextInput(label="Nama Quest",placeholder="Beli 1x",required=True);reward=discord.ui.TextInput(label="Reward Coins",placeholder="100",required=True)
    async def on_submit(self,i):
        try: d=jload(QUEST_FILE,[]);d.append({"nama":self.nama.value,"reward":int(self.reward.value),"by":str(i.user.id),"time":now_str()});jsave(QUEST_FILE,d);await i.response.send_message(f"✅ Quest {self.nama.value} dibuat! Reward {self.reward.value} coins!",ephemeral=True)
        except Exception as e: log_error("QUEST",e)
@bot.command(name="panel",aliases=["pengaturan","setting","settings","panel-mega","config"])
async def panel_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!",delete_after=5)
        await ctx.send(embed=make_mega_panel_embed(),view=MegaPanelView());await safe_delete(ctx.message)
    except Exception as e: log_error("PANEL_PREFIX",e)
@app_commands.command(name="panel",description="⚙️ PANEL PENGATURAN MEGA - Semua Pengaturan Jadi Satu!")
async def panel_slash(i:discord.Interaction):
    try:
        await i.response.defer(ephemeral=True)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!",ephemeral=True)
        await i.followup.send(embed=make_mega_panel_embed(),view=MegaPanelView(),ephemeral=True)
    except Exception as e: log_error("PANEL_SLASH",e);await safe_send_interaction(i,content="❌ Error panel!",ephemeral=True)
bot.tree.add_command(panel_slash)
@bot.command(name="pay",aliases=["payment","pembayaran","bayar","qris"])
async def pay_prefix(ctx):
    try: await ctx.send(embed=make_pay_embed(),view=PayView());await safe_delete(ctx.message)
    except Exception as e: log_error("PAY_PREFIX",e)
@app_commands.command(name="pay",description="💳 Lihat Pembayaran MIPI STORE - QRIS, DANA, OVO, GOPAY, Bank!")
async def pay_slash(i:discord.Interaction):
    try: await i.response.send_message(embed=make_pay_embed(),view=PayView())
    except Exception as e: log_error("PAY_SLASH",e)
bot.tree.add_command(pay_slash)
@bot.command(name="dana")
async def dana_prefix(ctx):
    try: await ctx.send(f"💙 **DANA • {CFG('shop_name')}**\nNomor: `{PAY('dana')}`\nNama: `{PAY('dana_name')}`\n\nKirim bukti TF di tiket ya!");await safe_delete(ctx.message)
    except Exception as e: log_error("DANA",e)
@bot.command(name="ovo")
async def ovo_prefix(ctx):
    try: await ctx.send(f"💜 **OVO • {CFG('shop_name')}**\nNomor: `{PAY('ovo')}`\nNama: `{PAY('ovo_name')}`");await safe_delete(ctx.message)
    except Exception as e: log_error("OVO",e)
@bot.command(name="gopay")
async def gopay_prefix(ctx):
    try: await ctx.send(f"💚 **GOPAY • {CFG('shop_name')}**\nNomor: `{PAY('gopay')}`\nNama: `{PAY('gopay_name')}`");await safe_delete(ctx.message)
    except Exception as e: log_error("GOPAY",e)
@bot.command(name="bank",aliases=["tf","transfer"])
async def bank_prefix(ctx):
    try: await ctx.send(f"🏦 **TRANSFER BANK • {CFG('shop_name')}**\n`{PAY('bank')}`\n`{PAY('bank2')}`");await safe_delete(ctx.message)
    except Exception as e: log_error("BANK",e)
@bot.command(name="order",aliases=["caraorder","cara-order","help","menu"])
async def order_prefix(ctx):
    try: await ctx.send(embed=make_order_embed(),view=WelcomeView());await safe_delete(ctx.message)
    except Exception as e: log_error("ORDER",e)
@app_commands.command(name="order",description="🛒 Cara Order di MIPI STORE")
async def order_slash(i:discord.Interaction):
    try: await i.response.send_message(embed=make_order_embed(),view=WelcomeView(),ephemeral=True)
    except Exception as e: log_error("ORDER_SLASH",e)
bot.tree.add_command(order_slash)
@bot.command(name="rate",aliases=["testi","review","ulasan","vouchme"])
async def rate_prefix(ctx):
    try: await ctx.send("⭐ Klik tombol di bawah buat rate!",view=RateView());await safe_delete(ctx.message)
    except Exception as e: log_error("RATE",e)
class RateView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Kasih Rating & Ulasan",style=discord.ButtonStyle.success,emoji="⭐",custom_id="rate_btn")
    async def rate(self,i,b):
        try: await i.response.send_modal(RateModal())
        except Exception as e: log_error("RATE_BTN",e)
@app_commands.command(name="rate",description="⭐ Kasih Rating & Ulasan Buat MIPI STORE")
async def rate_slash(i:discord.Interaction):
    try: await i.response.send_modal(RateModal())
    except Exception as e: log_error("RATE_SLASH",e)
bot.tree.add_command(rate_slash)
@bot.command(name="pricelist",aliases=["pl","priclist"])
async def pricelist_prefix(ctx):
    try: await ctx.send(view=make_pricelist_layout())
    except: await ctx.send(embed=make_pricelist_fallback(),view=PricelistFallbackView())
    await safe_delete(ctx.message)
@app_commands.command(name="pricelist",description="Lihat Pricelist MIPI STORE")
async def pricelist_slash(i:discord.Interaction):
    try: await i.response.send_message(view=make_pricelist_layout())
    except Exception as e:
        log_error("PL_SLASH",e)
        try:
            if not i.response.is_done(): await i.response.send_message(embed=make_pricelist_fallback(),view=PricelistFallbackView())
            else: await i.followup.send(embed=make_pricelist_fallback(),view=PricelistFallbackView())
        except: pass
bot.tree.add_command(pricelist_slash)
@bot.command(name="ticket",aliases=["tiket"])
async def ticket_prefix(ctx):
    try: await ctx.send(embed=make_ticket_panel(),view=TicketView());await safe_delete(ctx.message)
    except Exception as e: log_error("TICKET_PREFIX",e)
@app_commands.command(name="ticket",description="Kirim Panel Ticket")
async def ticket_slash(i:discord.Interaction):
    try:
        await i.response.defer(ephemeral=False)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!",ephemeral=True)
        await i.followup.send(embed=make_ticket_panel(),view=TicketView())
    except Exception as e: log_error("TICKET_SLASH",e)
bot.tree.add_command(ticket_slash)
@bot.command(name="topsultan")
async def topsultan_prefix(ctx):
    try: await ctx.send(embed=make_topsultan_embed());await safe_delete(ctx.message)
    except Exception as e: log_error("TOPSULTAN",e)
@bot.command(name="ping")
async def ping_prefix(ctx):
    try: await ctx.send(f"Pong! Bot nyala ✅ | Server: {ctx.guild.name} | Member: {ctx.guild.member_count} | Ping: `{round(bot.latency*1000)}ms`")
    except Exception as e: log_error("PING",e)
@bot.command(name="info",aliases=["serverinfo","server"])
async def info_prefix(ctx):
    try: await ctx.send(embed=make_info_embed(ctx.guild))
    except Exception as e: log_error("INFO",e)
@bot.command(name="profile",aliases=["me","profil","rank"])
async def profile_prefix(ctx,user:discord.Member=None):
    try: u=user or ctx.author;await ctx.send(embed=make_profile_embed(u))
    except Exception as e: log_error("PROFILE",e)
@bot.command(name="level",aliases=["lvl","xp"])
async def level_prefix(ctx,user:discord.Member=None):
    try: u=user or ctx.author;d=get_level_data(u.id);await ctx.send(f"📈 **{u.display_name}** - Level `{d['level']}` | XP `{d['xp']}/{d['level']*100}` | Coins `{d['coins']}`")
    except Exception as e: log_error("LEVEL",e)
@bot.command(name="leaderboard",aliases=["lb","top","ranking"])
async def lb_prefix(ctx):
    try:
        d=jload(LEVEL_FILE,{});top=sorted(d.items(),key=lambda x: x[1].get("xp",0)+(x[1].get("level",1)*100),reverse=True)[:10];txt="\n".join([f"**#{idx+1}** <@{uid}> - Level `{data.get('level',1)}` | `{data.get('coins',0)}` coins" for idx,(uid,data) in enumerate(top)]);await ctx.send(embed=discord.Embed(title="🏆 LEADERBOARD • MIPI STORE",description=txt or "Belum ada data!",color=GOLD))
    except Exception as e: log_error("LB",e)
@bot.command(name="daily",aliases=["claim","hadiah"])
async def daily_prefix(ctx):
    try:
        uid=ctx.author.id;d=get_level_data(uid)
        if d.get("daily")==today(): return await ctx.send("❌ Daily udah di claim hari ini! Besok lagi ya!")
        d["daily"]=today();save_level_data(uid,d);add_coins(uid,100);add_xp(uid,20);await ctx.send(f"🎉 Daily claimed! {ctx.author.mention} +100 Coins +20 XP!")
    except Exception as e: log_error("DAILY",e)
@bot.command(name="coin",aliases=["coins","saldo","balance","money"])
async def coin_prefix(ctx,user:discord.Member=None):
    try: u=user or ctx.author;await ctx.send(f"🪙 Coins **{u.display_name}**: `{get_coins(u.id)}`",view=CoinView())
    except Exception as e: log_error("COIN",e)
@bot.command(name="shop",aliases=["toko","store"])
async def shop_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="🛒 SHOP COINS • MIPI STORE",description="Tukar coins kamu!\n\n👑 **VIP Role** - 1000 Coins\n🎉 **Promo 10%** - 500 Coins\n📈 **XP Boost** - 200 Coins\n\nKlik tombol di bawah!",color=PINK),view=ShopView())
    except Exception as e: log_error("SHOP",e)
@bot.command(name="stock",aliases=["cekstock","stok"])
async def stock_prefix(ctx):
    try: await ctx.send(embed=make_stock_embed())
    except Exception as e: log_error("STOCK",e)
@bot.command(name="promo",aliases=["promosi","diskon"])
async def promo_prefix(ctx,code:str=None):
    try:
        if code:
            p=check_promo(code)
            if p: await ctx.send(f"🎉 Promo **{p['code']}** AKTIF! Diskon `{p['disc']}%` - {p['desc']}")
            else: await ctx.send("❌ Promo gak ketemu / udah expired!")
        else: await ctx.send(embed=make_promo_embed())
    except Exception as e: log_error("PROMO",e)
@bot.command(name="cekpromo",aliases=["cekdiskon"])
async def cekpromo_prefix(ctx,code:str):
    try: p=check_promo(code);await ctx.send(f"🎉 **{code.upper()}** - Diskon `{p['disc']}%` - {p['desc']}" if p else "❌ Promo gak ada!")
    except Exception as e: log_error("CEKPROMO",e)
@bot.command(name="cekharga",aliases=["cek","harga"])
async def cekharga_prefix(ctx,*,item:str="100 Robux"):
    try: await ctx.send(f"🔍 Cek harga **{item}** di `!pricelist` ya! Atau buka tiket buat tanya admin!")
    except Exception as e: log_error("CEKHARGA",e)
@bot.command(name="calculator",aliases=["calc","hitung","kalkulator"])
async def calc_prefix(ctx,harga:int=100000,disc:int=0):
    try: final=calc_price(harga,disc);await ctx.send(f"🧮 Harga: `{format_rp(harga)}` | Diskon: `{disc}%` | **Akhir: `{format_rp(final)}`**")
    except Exception as e: log_error("CALC",e)
@bot.command(name="giveaway",aliases=["ga","give"])
async def give_prefix(ctx):
    try: await ctx.send("🎁 Ketik `!panel` -> `Buat Giveaway` buat bikin giveaway! Atau klik tombol di bawah!",view=GiveawayView(1))
    except Exception as e: log_error("GIVE",e)
@bot.command(name="poll",aliases=["voting","vote"])
async def poll_prefix(ctx,*,q:str="Suka MIPI STORE?"):
    try: pid=nxt(POLL_FILE);d=jload(POLL_FILE,{});d[str(pid)]={"q":q,"yes":0,"no":0,"voted":[]};jsave(POLL_FILE,d);await ctx.send(embed=discord.Embed(title="📊 POLL",description=q,color=BLUE),view=PollView(pid))
    except Exception as e: log_error("POLL",e)
@bot.command(name="afk",aliases=["away"])
async def afk_prefix(ctx,*,alasan:str="AFK"):
    try: set_afk(ctx.author.id,alasan);await ctx.send(f"💤 {ctx.author.mention} AFK: `{alasan}`")
    except Exception as e: log_error("AFK_CMD",e)
@bot.command(name="suggest",aliases=["saran","ide"])
async def suggest_prefix(ctx,*,text:str=""):
    try:
        if not text: return await ctx.send("Cara: `!suggest Tambahin Robux Send dong`")
        n=add_suggest(ctx.author.id,text);await ctx.send(f"✅ Saran #{n} dikirim! Makasih!")
    except Exception as e: log_error("SUGGEST_CMD",e)
@bot.command(name="report",aliases=["lapor"])
async def report_prefix(ctx,user:discord.Member=None,*,alasan:str=""):
    try:
        if not user: return await ctx.send("Cara: `!report @user Penipu`")
        n=add_report(ctx.author.id,user.id,alasan);await ctx.send(f"✅ Laporan #{n} dikirim ke admin!")
    except Exception as e: log_error("REPORT_CMD",e)
@bot.command(name="feedback",aliases=["kritik"])
async def feedback_prefix(ctx,rating:int=5,*,text:str="Bagus!"):
    try: n=add_feedback(ctx.author.id,rating,text);await ctx.send(f"✅ Feedback #{n} dikirim! Makasih!")
    except Exception as e: log_error("FEEDBACK_CMD",e)
@bot.command(name="reminder",aliases=["remind","ingatkan"])
async def reminder_prefix(ctx,menit:int=10,*,pesan:str="Reminder"):
    try:
        await ctx.send(f"✅ Reminder di set {menit} menit lagi: `{pesan}`")
        async def _r():
            await asyncio.sleep(menit*60)
            try: await ctx.author.send(f"⏰ Reminder: {pesan}")
            except: pass
        asyncio.create_task(_r())
    except Exception as e: log_error("REMINDER_CMD",e)
@bot.command(name="quest",aliases=["misi"])
async def quest_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="🎯 QUEST • MIPI STORE",description="Quest hari ini:\n\n✅ Beli 1x - Reward 100 Coins\n✅ Kasih Rating - Reward 50 Coins\n✅ Invite 1 Teman - Reward 200 Coins\n✅ Claim Daily - Reward 100 Coins",color=PURPLE))
    except Exception as e: log_error("QUEST_CMD",e)
@bot.command(name="event",aliases=["acara"])
async def event_prefix(ctx):
    try: d=jload(EVENT_FILE,[]);txt="\n".join([f"🎪 **{e['nama']}** - Hadiah: `{e['hadiah']}`" for e in d[-5:]]);await ctx.send(embed=discord.Embed(title="🎪 EVENT • MIPI STORE",description=txt or "Belum ada event!",color=PURPLE))
    except Exception as e: log_error("EVENT_CMD",e)
@bot.command(name="orders",aliases=["myorder","pesanan"])
async def orders_prefix(ctx):
    try: o=get_orders(ctx.author.id);txt="\n".join([f"• `{x['produk']}` - Rp {x['nominal']} - {x['time']}" for x in o[-5:]]);await ctx.send(embed=discord.Embed(title="🛒 PESANAN KAMU",description=txt or "Belum ada pesanan!",color=BLUE))
    except Exception as e: log_error("ORDERS",e)
@bot.command(name="warns",aliases=["mywarn"])
async def warns_prefix(ctx,user:discord.Member=None):
    try: u=user or ctx.author;w=get_warns(u.id);await ctx.send(f"⚠️ Warns **{u.display_name}**: `{len(w)}`")
    except Exception as e: log_error("WARNS",e)
@bot.command(name="blacklist",aliases=["bl"])
async def bl_prefix(ctx,user:discord.Member=None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if not user: return await ctx.send("Cara: `!blacklist @user`")
        add_blacklist(user.id);await ctx.send(f"✅ {user.mention} di blacklist!")
    except Exception as e: log_error("BL",e)
@bot.command(name="unblacklist",aliases=["unbl"])
async def unbl_prefix(ctx,user:discord.Member=None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if not user: return await ctx.send("Cara: `!unblacklist @user`")
        remove_blacklist(user.id);await ctx.send(f"✅ {user.mention} di unblacklist!")
    except Exception as e: log_error("UNBL",e)
@bot.command(name="warn")
async def warn_prefix(ctx,user:discord.Member=None,*,alasan:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if not user: return await ctx.send("Cara: `!warn @user Spam`")
        n=add_warn(user.id,alasan,str(ctx.author.id));await ctx.send(f"✅ {user.mention} di warn! Total: `{n}`")
    except Exception as e: log_error("WARN_CMD",e)
@bot.command(name="addstock")
async def addstock_prefix(ctx,kategori:str="",jumlah:int=0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        total=add_stock(kategori.lower(),jumlah);await ctx.send(f"✅ Stock {kategori} sekarang `{total}`!")
    except Exception as e: log_error("ADDSTOCK_CMD",e)
@bot.command(name="addpromo")
async def addpromo_prefix(ctx,code:str="",disc:int=10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        d=load_promo();d.append({"code":code.upper(),"disc":disc,"desc":f"Diskon {disc}%","active":True});save_promo(d);await ctx.send(f"✅ Promo {code.upper()} dibuat!")
    except Exception as e: log_error("ADDPROMO_CMD",e)
@bot.command(name="addcoupon")
async def addcoupon_prefix(ctx,code:str="",disc:int=10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        d=load_coupon();d[code.upper()]=disc;save_coupon(d);await ctx.send(f"✅ Coupon {code.upper()} - {disc}% dibuat!")
    except Exception as e: log_error("ADDCOUPON",e)
@bot.command(name="broadcast",aliases=["bc","announce"])
async def bc_prefix(ctx,*,pesan:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        await ctx.send(embed=discord.Embed(title=f"📢 PENGUMUMAN • {CFG('shop_name')}",description=pesan,color=GOLD))
    except Exception as e: log_error("BC",e)
@bot.command(name="say",aliases=["pesan"])
async def say_prefix(ctx,*,pesan:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        await ctx.send(pesan);await safe_delete(ctx.message)
    except Exception as e: log_error("SAY",e)
@bot.command(name="clear",aliases=["purge"])
async def clear_prefix(ctx,jumlah:int=10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        await ctx.channel.purge(limit=jumlah+1);await ctx.send(f"✅ {jumlah} pesan dihapus!",delete_after=5)
    except Exception as e: log_error("CLEAR",e)
@bot.command(name="kick")
async def kick_prefix(ctx,user:discord.Member=None,*,alasan:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if user: await user.kick(reason=alasan);await ctx.send(f"✅ {user.mention} di kick!")
    except Exception as e: log_error("KICK",e)
@bot.command(name="ban")
async def ban_prefix(ctx,user:discord.Member=None,*,alasan:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if user: await user.ban(reason=alasan);await ctx.send(f"✅ {user.mention} di ban!")
    except Exception as e: log_error("BAN",e)
@bot.command(name="unban")
async def unban_prefix(ctx,*,name:str=""):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        bans=await ctx.guild.bans()
        for b in bans:
            if name.lower() in b.user.name.lower(): await ctx.guild.unban(b.user);return await ctx.send(f"✅ {b.user} di unban!")
        await ctx.send("❌ User gak ketemu di ban list!")
    except Exception as e: log_error("UNBAN",e)
@bot.command(name="timeout",aliases=["mute"])
async def timeout_prefix(ctx,user:discord.Member=None,menit:int=10):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if user: await user.timeout(timedelta(minutes=menit));await ctx.send(f"✅ {user.mention} di timeout {menit} menit!")
    except Exception as e: log_error("TIMEOUT",e)
@bot.command(name="untimeout",aliases=["unmute"])
async def untimeout_prefix(ctx,user:discord.Member=None):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if user: await user.timeout(None);await ctx.send(f"✅ {user.mention} di unmute!")
    except Exception as e: log_error("UNTIMEOUT",e)
@bot.command(name="givecoins",aliases=["giverole"])
async def givecoins_prefix(ctx,user:discord.Member=None,jumlah:int=0):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        if user: total=add_coins(user.id,jumlah);await ctx.send(f"✅ Coins {user.mention} sekarang `{total}`!")
    except Exception as e: log_error("GIVECOINS_CMD",e)
@bot.command(name="reset-pricelist")
async def reset_pl_cmd(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!",delete_after=5)
        json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);await ctx.send("✅ Pricelist di reset!")
    except Exception as e: log_error("RESET",e)
@bot.command(name="avatar",aliases=["av","pp"])
async def avatar_prefix(ctx,user:discord.Member=None):
    try: u=user or ctx.author;await ctx.send(embed=discord.Embed(title=f"Avatar {u.display_name}",color=PINK).set_image(url=u.display_avatar.url))
    except Exception as e: log_error("AVATAR",e)
@bot.command(name="banner")
async def banner_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="Banner MIPI STORE",color=PINK).set_image(url=CFG("banner")))
    except Exception as e: log_error("BANNER_CMD",e)
@bot.command(name="invite",aliases=["link"])
async def invite_prefix(ctx):
    try: await ctx.send(f"🔗 Invite MIPI STORE: https://discord.gg/mipistore\nInvite teman kamu, dapet 200 Coins!")
    except Exception as e: log_error("INVITE",e)
@bot.command(name="rules",aliases=["peraturan"])
async def rules_prefix(ctx):
    try: await ctx.send(embed=discord.Embed(title="📜 PERATURAN • MIPI STORE",description="1. Dilarang menipu / scam\n2. Dilarang spam\n3. Hormati admin & member lain\n4. Jangan TF sebelum admin konfirmasi\n5. Bukti TF wajib dikirim di tiket\n\nLanggar = Warn / Ban!",color=RED))
    except Exception as e: log_error("RULES",e)
@bot.command(name="open",aliases=["buka"])
async def open_prefix(ctx):
    try: await ctx.send("🏪 MIPI STORE **BUKA**! Silakan order! Ketik `!ticket` buat order!")
    except Exception as e: log_error("OPEN",e)
@bot.command(name="close",aliases=["tutup"])
async def close_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        await ctx.send("🏪 MIPI STORE **TUTUP** sementara! Besok buka lagi ya!")
    except Exception as e: log_error("CLOSE_CMD",e)
@bot.command(name="maintenance",aliases=["maint"])
async def maint_prefix(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!")
        c=load_cfg();c["maintenance"]=not c.get("maintenance",False);save_cfg(c);await ctx.send(f"🛠️ Maintenance: **{'ON' if c['maintenance'] else 'OFF'}**")
    except Exception as e: log_error("MAINT",e)
@bot.command(name="gift",aliases=["hadiah2"])
async def gift_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!gift @teman`")
        g=random_gift();add_coins(user.id,50);await ctx.send(f"🎁 {ctx.author.mention} ngasih gift ke {user.mention}! Hadiah: **{g}** +50 Coins!")
    except Exception as e: log_error("GIFT",e)
@bot.command(name="slot",aliases=["judi","gacha"])
async def slot_prefix(ctx):
    try:
        em=["🍒","🍋","⭐","💎","🔥","👑"];r=[random.choice(em) for _ in range(3)]
        if r[0]==r[1]==r[2]: add_coins(ctx.author.id,500);await ctx.send(f"{' '.join(r)} 🎉 JACKPOT! +500 Coins!")
        elif r[0]==r[1] or r[1]==r[2]: add_coins(ctx.author.id,100);await ctx.send(f"{' '.join(r)} Lumayan! +100 Coins!")
        else: await ctx.send(f"{' '.join(r)} Coba lagi! Gak dapet!")
    except Exception as e: log_error("SLOT",e)
@bot.command(name="dice",aliases=["dadu"])
async def dice_prefix(ctx):
    try: await ctx.send(f"🎲 {ctx.author.mention} dapet angka **{random.randint(1,6)}**!")
    except Exception as e: log_error("DICE",e)
@bot.command(name="coinflip",aliases=["flip","kointoss"])
async def flip_prefix(ctx):
    try: await ctx.send(f"🪙 Hasil: **{random.choice(['Kepala','Ekor'])}**!")
    except Exception as e: log_error("FLIP",e)
@bot.command(name="8ball",aliases=["tanya","ask"])
async def ball_prefix(ctx,*,q:str=""):
    try: await ctx.send(f"🎱 {random.choice(['Ya!','Tidak!','Mungkin!','Pasti!','Coba lagi!','Gak mungkin!'])} - {q}")
    except Exception as e: log_error("8BALL",e)
@bot.command(name="joke",aliases=["lawak"])
async def joke_prefix(ctx):
    try: await ctx.send(random.choice(["Kenapa Robux mahal? Karena yang jual ganteng! 😎","Admin MIPI STORE paling ramah sedunia!","Kenapa buyer suka MIPI? Karena fast & aman! 🔥","Jangan lupa claim daily ya!"]))
    except Exception as e: log_error("JOKE",e)
@bot.command(name="quote",aliases=["kata"])
async def quote_prefix(ctx):
    try: await ctx.send(random.choice(["\"Belanja di MIPI STORE, aman & terpercaya!\"","\"Robux murah? MIPI STORE aja!\"","\"Fast respon, fast proses!\"","\"Sultan? MIPI STORE tempatnya!\""]))
    except Exception as e: log_error("QUOTE",e)
@bot.command(name="meme",aliases=["lucu"])
async def meme_prefix(ctx```python
    try: await ctx.send(random.choice(["😂 Meme hari ini: Buyer bilang 'Kak, Robux nya kok cepet banget?' Admin: 'Ya iyalah, MIPI STORE!'","😂 Buyer: 'Min, bisa nego gak?' Admin: 'Bisa, nego sama tembok aja!'","😂 Kenapa MIPI STORE rame? Karena adminnya ganteng!"]))
    except Exception as e: log_error("MEME",e)
@bot.command(name="hug",aliases=["peluk"])
async def hug_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!hug @teman`")
        await ctx.send(f"🤗 {ctx.author.mention} memeluk {user.mention}! So sweet!")
    except Exception as e: log_error("HUG",e)
@bot.command(name="kiss",aliases=["cium"])
async def kiss_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!kiss @teman`")
        await ctx.send(f"😘 {ctx.author.mention} ngasih cipika cipiki ke {user.mention}!")
    except Exception as e: log_error("KISS",e)
@bot.command(name="pat",aliases=["elus"])
async def pat_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!pat @teman`")
        await ctx.send(f"🥰 {ctx.author.mention} ngelus-ngelus {user.mention}! Gemes!")
    except Exception as e: log_error("PAT",e)
@bot.command(name="ship",aliases=["jodoh"])
async def ship_prefix(ctx,u1:discord.Member=None,u2:discord.Member=None):
    try:
        if not u1 or not u2: return await ctx.send("Cara: `!ship @a @b`")
        p=random.randint(0,100);await ctx.send(f"💖 {u1.mention} + {u2.mention} = **{p}%** cocok!\n{'💍 JODOH BANGET!' if p>80 else '💔 Kurang cocok!' if p<30 else '💕 Lumayan!'}")
    except Exception as e: log_error("SHIP",e)
@bot.command(name="love",aliases=["cinta"])
async def love_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!love @teman`")
        await ctx.send(f"❤️ {ctx.author.mention} sayang banget sama {user.mention}!")
    except Exception as e: log_error("LOVE",e)
@bot.command(name="slap",aliases=["tampar"])
async def slap_prefix(ctx,user:discord.Member=None):
    try:
        if not user: return await ctx.send("Cara: `!slap @teman`")
        await ctx.send(f"👋 {ctx.author.mention} nampar {user.mention}! Sakit tuh!")
    except Exception as e: log_error("SLAP",e)
@bot.command(name="sayhi",aliases=["hi","halo","hello"])
async def hi_prefix(ctx):
    try: await ctx.send(f"👋 Halo {ctx.author.mention}! Selamat datang di {CFG('shop_name')}! Ketik `!order` buat belanja!")
    except Exception as e: log_error("HI",e)
@bot.command(name="bye",aliases=["dadah"])
async def bye_prefix(ctx):
    try: await ctx.send(f"👋 Bye bye {ctx.author.mention}! Ditunggu order berikutnya ya!")
    except Exception as e: log_error("BYE",e)
@bot.command(name="goodmorning",aliases=["pagi"])
async def pagi_prefix(ctx):
    try: await ctx.send(f"🌅 Selamat pagi {ctx.author.mention}! Semoga hari ini banyak rezeki! Jangan lupa `!daily`!")
    except Exception as e: log_error("PAGI",e)
@bot.command(name="goodnight",aliases=["malam","tidur"])
async def malam_prefix(ctx):
    try: await ctx.send(f"🌙 Selamat tidur {ctx.author.mention}! Mimpi indah ya! Besok order lagi di MIPI STORE!")
    except Exception as e: log_error("MALAM",e)
@bot.command(name="thanks",aliases=["makasih","thx"])
async def thanks_prefix(ctx):
    try: await ctx.send(f"❤️ Sama-sama {ctx.author.mention}! Makasih udah belanja di {CFG('shop_name')}!")
    except Exception as e: log_error("THANKS",e)
@bot.command(name="welcome",aliases=["selamatdatang"])
async def welcome_prefix(ctx):
    try: await ctx.send(embed=make_welcome_embed(ctx.author),view=WelcomeView())
    except Exception as e: log_error("WELCOME_CMD",e)
@bot.command(name="vouch")
async def vouch_prefix(ctx,user:discord.Member=None,produk:str="Payout (20Kx)",rating:int=5,*,ulasan:str="Fast & Aman"):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!",delete_after=5)
        if user is None: return await ctx.send("Cara: `!vouch @buyer Payout (20Kx) 5 Fast banget`")
        rating=max(1,min(5,rating));num=nxt(VOUCH_FILE);e=make_vouch_embed(num,user.mention,produk,rating,ulasan,CFG("shop_name"),f"#MIPI-{num}");ch=bot.get_channel(VOUCH_CHANNEL_ID)
        if ch is None:
            try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
            except: ch=None
        if ch: await ch.send(embed=e);await ctx.send(f"✅ Vouch untuk {user.mention} berhasil!")
        else: await ctx.send(embed=e)
    except Exception as e: log_error("VOUCH_PREFIX",e)
@app_commands.command(name="vouch",description="Buat Vouch Manual (Admin)")
@app_commands.describe(user="Tag pembeli",produk="Contoh: Payout (20Kx)",rating="Rating 1-5",ulasan="Ulasan buyer")
async def vouch_slash(i:discord.Interaction,user:discord.Member,produk:str="Payout (20Kx)",rating:int=5,ulasan:str="Fast & Aman"):
    try:
        await i.response.defer(ephemeral=True)
        if not is_admin_slash(i): return await i.followup.send("❌ Admin only!",ephemeral=True)
        rating=max(1,min(5,rating));num=nxt(VOUCH_FILE);e=make_vouch_embed(num,user.mention,produk,rating,ulasan,CFG("shop_name"),f"#MIPI-{num}");ch=bot.get_channel(VOUCH_CHANNEL_ID)
        if ch is None:
            try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
            except: ch=None
        if ch: await ch.send(embed=e);await i.followup.send(f"✅ Vouch untuk {user.mention} berhasil!",ephemeral=True)
        else: await i.followup.send(embed=e,ephemeral=True)
    except Exception as e: log_error("VOUCH_SLASH",e);await safe_send_interaction(i,content="❌ Error vouch!",ephemeral=True)
bot.tree.add_command(vouch_slash)
@app_commands.command(name="daily",description="Claim Daily +100 Coins!")
async def daily_slash(i:discord.Interaction):
    try: await do_daily(i)
    except Exception as e: log_error("DAILY_SLASH",e)
bot.tree.add_command(daily_slash)
@app_commands.command(name="profile",description="Lihat Profile Kamu")
async def profile_slash(i:discord.Interaction,user:discord.Member=None):
    try: u=user or i.user;await i.response.send_message(embed=make_profile_embed(u),ephemeral=True)
    except Exception as e: log_error("PROFILE_SLASH",e)
bot.tree.add_command(profile_slash)
@app_commands.command(name="stock",description="Lihat Stock MIPI STORE")
async def stock_slash(i:discord.Interaction):
    try: await i.response.send_message(embed=make_stock_embed(),ephemeral=True)
    except Exception as e: log_error("STOCK_SLASH",e)
bot.tree.add_command(stock_slash)
@app_commands.command(name="promo",description="Lihat Promo MIPI STORE")
async def promo_slash(i:discord.Interaction):
    try: await i.response.send_message(embed=make_promo_embed(),ephemeral=True)
    except Exception as e: log_error("PROMO_SLASH",e)
bot.tree.add_command(promo_slash)
@app_commands.command(name="help",description="Lihat Semua Command MIPI STORE")
async def help_slash(i:discord.Interaction):
    try: await i.response.send_message(embed=make_help_embed(),ephemeral=True)
    except Exception as e: log_error("HELP_SLASH",e)
bot.tree.add_command(help_slash)
@bot.event
async def on_ready():
    try:
        bot.add_view(TicketView());bot.add_view(TicketControlView());bot.add_view(MegaPanelView());bot.add_view(WelcomeView());bot.add_view(PricelistFallbackView());bot.add_view(PayView());bot.add_view(RateView());bot.add_view(CoinView());bot.add_view(ShopView())
        print(f"✅ Bot online sebagai {bot.user} | Server: {GUILD_ID} | 1000 BARIS MODE ON!")
        try: synced=await bot.tree.sync(guild=GUILD);print(f"✅ Sync {len(synced)} slash ke server {GUILD_ID}!")
        except Exception as e: log_error("SYNC_GUILD",e);synced=await bot.tree.sync();print(f"✅ Sync global {len(synced)}!")
    except Exception as e: log_error("ON_READY",e)
if __name__=="__main__":
    try:
        if not TOKEN: print("❌ DISCORD_TOKEN GAK KETEMU!")
        else: print("🚀 MIPI STORE Bot Starting... 1000 Baris Rapet + Modern + Pay + Stock + Promo + Giveaway + Level + Coins ON!");bot.run(TOKEN)
    except Exception as e: log_error("BOT_RUN",e)
