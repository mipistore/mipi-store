import discord
from discord.ext import commands
from discord import app_commands
import asyncio, json, os, traceback, random
from datetime import datetime
TOKEN=os.getenv("DISCORD_TOKEN")
GUILD_ID=1577133772325781554
GUILD=discord.Object(id=GUILD_ID)
intents=discord.Intents.default();intents.message_content=True;intents.members=True;intents.guilds=True;intents.dm_messages=True
bot=commands.Bot(command_prefix="!",intents=intents)
# ===== SETTING =====
ADMIN_IDS=[123456789012345678]
LOG_CHANNEL_ID=1577221997166067754;VOUCH_CHANNEL_ID=1561769924085686384;REPUTATION_CHANNEL_ID=1577220129840955422;WELCOME_CHANNEL_ID=1577133772325781554
BANNER_MIPI="https://raw.githubusercontent.com/mipistore/mipi-music-bot/main/IMG_7920.jpeg"
def is_admin_slash(i): return i.user.id in ADMIN_IDS or (i.guild and i.user.guild_permissions.administrator)
def is_admin_ctx(ctx): return ctx.author.id in ADMIN_IDS or ctx.author.guild_permissions.administrator
PINK=0xFF70A6;BLUE=0x5865F2;DARK=0x2B2D31;MODERN=0x1E1F22;GREEN=0x57F287;GOLD=0xFEE75C
PL_FILE="pricelist.json";TICKET_FILE="ticket_counter.json";VOUCH_FILE="vouch_counter.json";REP_FILE="reputation_counter.json";EMOJI_FILE="emoji_config.json";CFG_FILE="config.json"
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
# ===== CONFIG MODERN =====
CFG_DEFAULT={"banner":BANNER_MIPI,"welcome_on":True,"dm_promo_on":True,"dm_review_on":True,"auto_vouch":True,"welcome_text":"Selamat Datang di MIPI STORE!","promo_text":"Halo! Lagi cari Robux murah & aman? MIPI STORE tempatnya!","color":MODERN,"ticket_category":"TICKET","greeting":"Halo","shop_name":"MIPI STORE","owner":"RafixMP"}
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
EMOJI_DEFAULT={"ticket":"🎫","close":"🔒","claim":"🛡️","done":"✅","pricelist":"🏷️","vouch":"📌","vouch_star":"⭐","reputation":"⭐","buyer":"👤","produk":"➕","nominal":"🪙","tanggal":"📅","status":"✅","testi":"🎫","thanks":"🌟","fire":"🔥","crown":"👑","rocket":"🚀","diamond":"💎"}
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
# ===== PRICELIST =====
PRICELIST_DEFAULT={
"vilog":{"title":"Robux Vilog","emoji":"📁","items":"• 100 Robux - Rp 18.500\n• 200 Robux - Rp 35.000\n• 300 Robux - Rp 51.000\n• 400 Robux - Rp 68.000\n• 500 Robux - Rp 80.000\n• 600 Robux - Rp 97.000\n• 700 Robux - Rp 114.000\n• 800 Robux - Rp 132.000\n• 900 Robux - Rp 151.000\n• 1000 Robux - Rp 160.000\n• 1500 Robux - Rp 245.000\n• 2000 Robux - Rp 310.000\n• 5000 Robux - Rp 775.000\n• 10000 Robux - Rp 1.500.000"},
"send":{"title":"Robux Send","emoji":"📁","items":"• 100 Robux - Rp 15.500\n• 200 Robux - Rp 31.000\n• 300 Robux - Rp 46.500\n• 400 Robux - Rp 62.000\n• 500 Robux - Rp 73.000\n• 600 Robux - Rp 88.000\n• 700 Robux - Rp 108.000\n• 800 Robux - Rp 118.000\n• 900 Robux - Rp 133.000\n• 1000 Robux - Rp 145.000\n• 1500 Robux - Rp 218.000\n• 2000 Robux - Rp 290.000\n• 5000 Robux - Rp 725.000\n• 10000 Robux - Rp 1.450.000"},
"payout":{"title":"Robux Payout","emoji":"📁","items":"• 500 Robux - Rp 67.500\n• 1000 Robux - Rp 135.000\n• 1500 Robux - Rp 202.500\n• 2000 Robux - Rp 270.000\n• 5000 Robux - Rp 675.000\n• 10000 Robux - Rp 1.350.000\n• Min Order 500 | Rate 135"},
"serverboost":{"title":"Server Boost","emoji":"📁","items":"• [1 BULAN]\n• 2x Boost - Rp 25.000\n• 4x Boost - Rp 40.000\n• 6x Boost - Rp 55.000\n• 14x Boost - Rp 120.000\n• [3 BULAN]\n• 2x Boost - Rp 35.000\n• 4x Boost - Rp 60.000\n• 6x Boost - Rp 85.000\n• 14x Boost - Rp 165.000\n• 20x Boost - Rp 200.000"},
"nitro":{"title":"Nitro Boost - Via Login","emoji":"📁","items":"• Nitro Boost 1 Bulan - HABIS (Harga Asli Rp 20.000)\n• Nitro Boost 3 Bulan - Rp 35.000"},
"robloxplus":{"title":"Roblox Plus","emoji":"📁","items":"• Roblox Plus - Chat Admin Untuk Harga\n• Fast & Aman"},
"offsale":{"title":"Item Offsale","emoji":"📁","items":"• [BEST SELLER]\n• Evil Clown Mask - Rp 130.000\n• Delinquent Demon - Rp 230.000\n• Doggy Backpack - Rp 75.000\n• Flaming Hot Chip Head - Rp 105.000\n• Sparkling Robux Shades - Rp 80.000\n• [CATALOG]\n• Knife Crown - Rp 45.000\n• Mardi Gras Steampunk Mask - Rp 70.000\n• Cyberpunk Wolf Hat - Rp 120.000\n• Hungry Orca - Rp 40.000\n• Raven Hunter Hood - Rp 50.000\n• Void Sheep Shoulder Pet - Rp 30.000\n• Clutch Missile Launcher - Rp 45.000\n• Arsenal Bundle - Rp 160.000\n• Freaky Ply Face - Rp 25.000\n• Virtual Nomad Bundle - Rp 30.000\n• World Zero Void Sheep Bundle - Rp 75.000\n• Tech Head Hat - Rp 150.000\n• Futuristic Mech Sled - Rp 70.000\n• Tiki Shoulder Buddy - Rp 125.000\n• Irradiated Sea Monster Hood - Rp 170.000\n• Plasma Wings - Rp 370.000\n• Horus Wings - Rp 420.000\n• Quartz Bird - Rp 430.000\n• Exclusive Bananadier Skin - Rp 450.000\n• Ravenous Witch Hat - Rp 820.000\n• [PREMIUM]\n• Snow Covered Ice Wings - Rp 650.000\n• Blue Steel Mohawk Helmet - Rp 630.000\n• Anubis Headdress - Rp 630.000\n• Lion Sallet - Rp 635.000\n• The Horse Fair Horse - Rp 630.000\n• Coconut Pauldrons - Rp 950.000\n• Hovering UFO - Rp 1.100.000\n• Peanut Butter and Jelly Hat - Rp 1.650.000\n• Bubbler Headphones - Rp 3.500.000"},
"limited":{"title":"Item Limited 8-BIT","emoji":"📁","items":"• Royal Crown - Rp 2.300.000\n• Hp Bar - Rp 850.000\n• Tabby Cat - Rp 750.000\n• Extra - Rp 700.000\n• Coin - Rp 700.000\n• ALL ITEM CLEAN, BERGARANSI - READY"},
"jasabot":{"title":"Jasa Buat Bot","emoji":"📁","items":"• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000\n• GOD - Rp 500.000"},
"jasasetup":{"title":"Jasa Setup DC","emoji":"📁","items":"• SIMPLE - Rp 25.000\n• MEDIUM - Rp 50.000\n• FULL - Rp 100.000\n• PREMIUM - Rp 150.000\n• SULTAN - Rp 250.000"},
"perbaikidc":{"title":"Perbaiki DC Dan Tambah Sistem","emoji":"📁","items":"• [PERBAIKI]\n• Perbaiki Biasa - Rp 15.000\n• Perbaiki Susah - Rp 50.000\n• [TAMBAH SISTEM]\n• Tambah Simple - Rp 15.000\n• Tambah Sedang - Rp 30.000\n• Tambah Banyak - Rp 50.000"}}
def load_pl():
    try:
        d=json.load(open(PL_FILE));old={"via_username","via_login","via_komunitas","plus","gig","gamepass","akun"}
        if not isinstance(d,dict) or len(d)==0 or any(k in d for k in old): json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);return PRICELIST_DEFAULT
        return {k:{"title":v.get("title") or k.upper(),"emoji":v.get("emoji") or "📁","items":v.get("items") or "• Barang baru - Rp 0"} for k,v in d.items() if isinstance(v,dict)}
    except: json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);return PRICELIST_DEFAULT
def save_pl(d):
    try: json.dump(d,open(PL_FILE,"w"),indent=2)
    except Exception as e: log_error("SAVE_PL",e)
for f,default in [(PL_FILE,PRICELIST_DEFAULT),(EMOJI_FILE,EMOJI_DEFAULT),(CFG_FILE,CFG_DEFAULT)]:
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
ticket_data={};review_data={}
# ===== EMBEDS MODERN =====
def make_vouch_embed(num,buyer,produk,rating,ulasan,seller,tid):
    stars=E("vouch_star")*max(1,min(5,rating))
    e=discord.Embed(title=f"{E('vouch')} VOUCH #{num} • {CFG('shop_name')}",description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('buyer')} **Pelanggan:** {buyer}\n{E('produk')} **Produk:** `{produk}`\n{E('vouch_star')} **Rating:** {stars} `( {rating} / 5 )`\n{E('thanks')} **Ulasan:** `{ulasan}`\n{E('claim')} **Seller:** `{seller}`\n{E('testi')} **ID Tiket:** `{tid}`\n\n━━━━━━━━━━━━━━━━━━━━━━",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} • Terima Kasih Sudah Percaya!");return e
def make_rep_embed(num,buyer,produk,nominal,tgl):
    e=discord.Embed(title=f"{E('reputation')} PESANAN SELESAI • {CFG('shop_name')}",description=f"━━━━━━━━━━━━━━━━━━━━━━\n\n{E('testi')} **No Testi:** `#{num}`\n{E('buyer')} **Pembeli:** {buyer}\n{E('produk')} **Produk:** `{produk}`\n{E('nominal')} **Nominal:** `Rp {nominal}`\n{E('tanggal')} **Tanggal:** `{tgl}`\n{E('status')} **Status:** `Done ✅`\n\n━━━━━━━━━━━━━━━━━━━━━━\n\n{E('thanks')} *Terima kasih sudah membeli dan mempercayai toko kami!*",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=CFG("shop_name"));return e
def make_ticket_panel():
    return discord.Embed(title=f"{E('ticket')} PUSAT TIKET • {CFG('shop_name')}",description="━━━━━━━━━━━━━━━━━━━━━━━━━━\n\nTiket ini digunakan khusus untuk pemesanan produk dan bantuan layanan transaksi resmi **MIPI STORE**.\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n🔹 *Klik tombol **Buka Tiket** di bawah untuk memulai pesanan Anda.*\n🔹 *Fast Respon • Aman • Terpercaya*",color=DARK)
def make_welcome_embed(member):
    e=discord.Embed(title=f"👋 {CFG('welcome_text')}",description=f"Halo {member.mention}, selamat datang di **{CFG('shop_name')}**! 🎉\n\n🔥 **Robux Termurah & Teraman!**\n💎 **Nitro • Boost • Item Limited • Jasa Bot**\n⭐ **100% Aman, Fast Respon, Banyak Testi!**\n\n👇 **Mau belanja? Klik tombol di bawah!**",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    e.set_footer(text=f"{CFG('shop_name')} • Member ke-{member.guild.member_count}");return e
# ===== WELCOME + AUTO DM - BIKIN ORANG TERTARIK! =====
@bot.event
async def on_member_join(member):
    try:
        if not CFG("welcome_on"): return
        # 1. Kirim Welcome di channel
        ch=bot.get_channel(WELCOME_CHANNEL_ID)
        if ch is None:
            try: ch=await bot.fetch_channel(WELCOME_CHANNEL_ID)
            except: ch=None
        if ch:
            view=WelcomeView()
            await ch.send(content=f"👋 {member.mention} baru join! Selamat datang!",embed=make_welcome_embed(member),view=view)
        # 2. DM Promo langsung!
        if CFG("dm_promo_on"):
            try:
                e=discord.Embed(title=f"👋 Halo {member.display_name}! Selamat Datang di {CFG('shop_name')}!",description=f"{CFG('promo_text')}\n\n🔥 **Promo Hari Ini:**\n• Robux Send Mulai Rp 15.500!\n• Payout Rate 135!\n• Nitro 3 Bulan Cuma Rp 35.000!\n\n👇 **Langsung cek pricelist di server!**",color=PINK)
                if CFG("banner"): e.set_image(url=CFG("banner"))
                await member.send(embed=e,view=WelcomeView())
            except: pass
    except Exception as e: log_error("WELCOME",e)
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
    @discord.ui.button(label="Lihat Vouch",style=discord.ButtonStyle.secondary,emoji="⭐",custom_id="welcome_vouch")
    async def v(self,i,b):
        try: await i.response.send_message("⭐ Cek channel vouch ya! Banyak banget testi real dari buyer!",ephemeral=True)
        except: pass
# ===== DM REVIEW - BOT NGE-DM MINTA RATING! =====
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
        try:
            review_data[i.user.id]={"rep":self.rep_num,"produk":self.produk,"nominal":self.nominal,"rating":rating}
            await i.response.send_modal(ReviewUlasanModal(rating))
        except Exception as e: log_error("REVIEW_STARS",e)
class ReviewUlasanModal(discord.ui.Modal,title="⭐ Kasih Ulasan Yuk!"):
    ulasan=discord.ui.TextInput(label="Ulasan Kamu",placeholder="Contoh: Fast banget, admin ramah, recommended!",required=True,max_length=200)
    async def on_submit(self,i):
        try:
            d=review_data.get(i.user.id)
            if not d: return await i.response.send_message("❌ Data review gak ketemu!",ephemeral=True)
            num=nxt(VOUCH_FILE)
            e=make_vouch_embed(num,i.user.mention,d["produk"],d["rating"],self.ulasan.value,CFG("shop_name"),f"#MIPI-{d['rep']}")
            ch=bot.get_channel(VOUCH_CHANNEL_ID)
            if ch is None:
                try: ch=await bot.fetch_channel(VOUCH_CHANNEL_ID)
                except: ch=None
            if ch: await ch.send(embed=e)
            await i.response.send_message(f"⭐ Makasih udah kasih rating {d['rating']} + ulasan! Vouch kamu udah ke-post di vouch channel! ❤️",ephemeral=True)
            # Kasih bonus pesan
            try: await i.user.send(f"🎉 Makasih udah belanja di {CFG('shop_name')}! Ditunggu order berikutnya ya! 🔥")
            except: pass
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
# ===== TICKET =====
class TicketFormModal(discord.ui.Modal,title="Formulir Pemesanan Tiket"):
    jenis=discord.ui.TextInput(label="Jenis Produk",placeholder="Contoh: Nitro Boost",required=True,max_length=100)
    jumlah=discord.ui.TextInput(label="Jumlah Produk",placeholder="1",default="1",required=True,max_length=10)
    catatan=discord.ui.TextInput(label="Catatan Tambahan",placeholder="Tuliskan catatan tambahan jika ada...",required=False,style=discord.TextStyle.paragraph,max_length=1000)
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
    produk=discord.ui.TextInput(label="Produk",placeholder="Contoh: Payout (20Kx)",required=True,max_length=100)
    nominal=discord.ui.TextInput(label="Nominal",placeholder="Contoh: 2300000",required=True,max_length=50)
    link_foto=discord.ui.TextInput(label="Link Foto Bukti",placeholder="Paste link foto bukti disini",required=True,max_length=500)
    async def on_submit(self,i):
        try:
            data=ticket_data.get(i.channel.id)
            if not data: return await i.response.send_message("❌ Data ticket gak ketemu!",ephemeral=True)
            raw=self.nominal.value.replace("Rp","").replace("rp","").replace(".","").replace(",","").replace(" ","").strip()
            try: nominal_str=f"{int(raw):,}".replace(",",".")
            except: nominal_str=self.nominal.value
            data["rep_produk"]=self.produk.value;data["rep_nominal"]=nominal_str;data["rep_link_foto"]=self.link_foto.value.strip()
            await i.response.send_message(f"✅ Produk: **{self.produk.value}**\n✅ Nominal: **{nominal_str}**\n✅ Link Foto: **Udah di isi!**\n\nLangsung kirim reputation + DM review ke buyer ya...",ephemeral=False)
            await send_reputation_and_close(i.channel,i.user,[],link_foto=data["rep_link_foto"])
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
        # DM REVIEW KE BUYER!
        await send_dm_review(data['user'],rep_num,data.get("rep_produk",data['jenis']),data.get("rep_nominal","0"))
        now=datetime.now();dur=now-data["created"];jam=int(dur.total_seconds()//3600);menit=int((dur.total_seconds()%3600)//60)
        log_ch=bot.get_channel(LOG_CHANNEL_ID)
        if log_ch is None:
            try: log_ch=await bot.fetch_channel(LOG_CHANNEL_ID)
            except: log_ch=None
        if log_ch:
            le=discord.Embed(title=f"🎫 LOG TIKET • #MIPI-{data['num']}",color=BLUE);le.add_field(name="🔹 Informasi Tiket",value="\u200b",inline=False);le.add_field(name="Pelanggan",value=f"<@{data['user']}>",inline=False);le.add_field(name="Ditutup Oleh",value=f"{closer.mention}",inline=False);le.add_field(name="Waktu Dibuat",value=data["created"].strftime("%B %d, %Y at %I:%M %p"),inline=False);le.add_field(name="Waktu Ditutup",value=now.strftime("%B %d, %Y at %I:%M %p"),inline=False);le.add_field(name="Durasi Layanan",value=f"`{jam} Jam {menit} Menit`",inline=False);le.add_field(name="➕ Detail Pesanan",value="\u200b",inline=False);le.add_field(name="Produk",value=f"`{data.get('rep_produk',data['jenis'])}`",inline=False);le.add_field(name="Jumlah",value=f"`{data['jumlah']}`",inline=False);le.add_field(name="Total Transaksi",value=f"`Rp {data.get('rep_nominal','0')}`",inline=False);le.add_field(name="Catatan",value=f"`{data['catatan'] or '-'}`",inline=False);await log_ch.send(embed=le)
        await channel.send(f"✅ Reputation **#{rep_num}** berhasil di kirim!\n⭐ Bot udah nge-DM buyer buat minta rating!\n🔒 Tiket ditutup, menghapus channel dalam 5 detik...");await asyncio.sleep(5)
        try: await channel.delete()
        except: pass
    except Exception as e: log_error("SEND_REP_CLOSE",e)
async def close_ticket_logic(i,data):
    try:
        try:
            if not i.response.is_done(): await i.response.defer(ephemeral=True)
        except: pass
        now=datetime.now();dur=now-data["created"];jam=int(dur.total_seconds()//3600);menit=int((dur.total_seconds()%3600)//60)
        log_ch=bot.get_channel(LOG_CHANNEL_ID)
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
            data["claimed_by"]=i.user.id;b.label=f"Diklaim: {i.user.display_name}";b.disabled=True
            await i.response.send_message(f"🛡️ Ticket di klaim oleh {i.user.mention}!",ephemeral=False)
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
async def create_ticket_new(i,jenis,jumlah,catatan):
    try:
        await i.response.defer(ephemeral=True);g=i.guild;cat=discord.utils.get(g.categories,name=CFG("ticket_category"))
        if not cat: cat=await g.create_category(CFG("ticket_category"))
        num=nxt(TICKET_FILE);ch=await g.create_text_channel(f"ticket-{num}",category=cat);await ch.set_permissions(g.default_role,view_channel=False);await ch.set_permissions(i.user,view_channel=True,send_messages=True,read_message_history=True)
        ticket_data[ch.id]={"num":num,"user":i.user.id,"jenis":jenis,"jumlah":jumlah,"catatan":catatan,"created":datetime.now(),"claimed_by":None}
        e=discord.Embed(title=f"{E('ticket')} Tiket #MIPI-{num} • {CFG('shop_name')}",description=f"Halo {i.user.mention}, staff kami akan segera melayani pesanan Anda.\n\n✨ **Jenis Produk:** `{jenis}`\n✨ **Jumlah Produk:** `{jumlah}`\n**Catatan Tambahan:**\n> {catatan if catatan else '-'}\n",color=PINK)
        if CFG("banner"): e.set_image(url=CFG("banner"))
        e.set_footer(text=f"Tiket ID: MIPI-{num} | Pembuat: {i.user.name}");e.timestamp=datetime.now()
        await ch.send(content=f"🔔 {i.user.mention} membuka tiket! <@&{ADMIN_IDS[0]}>",embed=e,view=TicketControlView());await i.followup.send(f"✅ Tiket kamu dibuat! {ch.mention}",ephemeral=True)
    except Exception as e: log_error("CREATE_TICKET",e);await safe_send_interaction(i,content="❌ Gagal bikin tiket!",ephemeral=True)
# ===== PRICELIST MODERN RAPET + DI DALAM =====
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        d=load_pl();opts=[discord.SelectOption(label=v.get("title",k.upper())[:100],value=k,description="Klik buat liat harga") for k,v in d.items()]
        super().__init__(placeholder="Pilih Kategori Produk (Robux / Akun)",options=opts,custom_id="pl_select_v2")
    async def callback(self,i):
        try:
            d=load_pl()[self.values[0]];e=discord.Embed(title=f"{d.get('emoji','📁')} {d.get('title','')} • {CFG('shop_name')}",description=f"{d.get('items','')}\n\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar.*\n-# *• Fast & Aman • {CFG('shop_name')}*",color=DARK)
            if CFG("banner"): e.set_image(url=CFG("banner"))
            await i.response.send_message(embed=e,ephemeral=True)
        except Exception as e: log_error("PL_SELECT",e);await safe_send_interaction(i,content="❌ Gagal liat harga!",ephemeral=True)
def make_pricelist_layout():
    text=f"# 🏷️ DAFTAR HARGA ROBUX • {CFG('shop_name')}\n**Silakan pilih kategori produk pada menu dropdown di bawah:**\n-# *• Harga sewaktu-waktu dapat berubah mengikuti rate pasar. • Rincian harga akan muncul secara privat.*"
    layout=discord.ui.LayoutView()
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
# ===== PANEL PENGATURAN MEGA - 20+ TOMBOL! =====
def make_mega_panel_embed():
    c=load_cfg()
    return discord.Embed(title=f"⚙️ PANEL PENGATURAN MEGA • {c['shop_name']}",description=f"Halo Raf! 👑\nSemua pengaturan ada di sini! Tinggal klik tombol di bawah!\n\n**📊 STATUS SAAT INI:**\n🖼️ Banner: `{'ON' if c['banner'] else 'OFF'}`\n👋 Welcome: `{'ON' if c['welcome_on'] else 'OFF'}`\n📩 DM Promo: `{'ON' if c['dm_promo_on'] else 'OFF'}`\n⭐ DM Review: `{'ON' if c['dm_review_on'] else 'OFF'}`\n🏪 Nama Toko: `{c['shop_name']}`\n\n👇 **Pilih yang mau diatur:**",color=PINK)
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
        try: d=load_emoji();txt="\n".join([f"{v} = `{k}`" for k,v in d.items()]);await i.response.send_message(embed=discord.Embed(title="👀 Semua Emoji • MIPI STORE",description=txt,color=PINK),ephemeral=True)
        except Exception as e: log_error("MEGA10",e)
    @discord.ui.button(label="Toggle Welcome ON/OFF",style=discord.ButtonStyle.primary,emoji="👋",custom_id="mega_welcome")
    async def b11(self,i,b):
        try: c=load_cfg();c["welcome_on"]=not c["welcome_on"];save_cfg(c);await i.response.send_message(f"👋 Welcome sekarang: **{'ON' if c['welcome_on'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA11",e)
    @discord.ui.button(label="Toggle DM Promo ON/OFF",style=discord.ButtonStyle.primary,emoji="📩",custom_id="mega_dm_promo")
    async def b12(self,i,b):
        try: c=load_cfg();c["dm_promo_on"]=not c["dm_promo_on"];save_cfg(c);await i.response.send_message(f"📩 DM Promo sekarang: **{'ON' if c['dm_promo_on'] else 'OFF'}**",ephemeral=True)
        except Exception as e: log_error("MEGA12",e)
    @discord.ui.button(label="Toggle DM Review ON/OFF",style=discord.ButtonStyle.primary,emoji="⭐",custom_id="mega_dm_review")
    async def b13(self,i,b):
        try: c=load_cfg();c["dm_review_on"]=not c["dm_review_on"];save_cfg(c);await i.response.send_message(f"⭐ DM Review sekarang: **{'ON' if c['dm_review_on'] else 'OFF'}**",ephemeral=True)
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
        try: await send_dm_review(i.user.id,999,"Test Produk","100000");await i.response.send_message("✅ DM Review test udah dikirim ke DM lu! Cek DM!",ephemeral=True)
        except Exception as e: log_error("MEGA19",e)
    @discord.ui.button(label="Lihat Statistik",style=discord.ButtonStyle.primary,emoji="📊",custom_id="mega_stat")
    async def b20(self,i,b):
        try: await i.response.send_message(f"📊 **Statistik MIPI STORE**\n🎫 Total Tiket: `{cnt(TICKET_FILE)}`\n📌 Total Vouch: `{cnt(VOUCH_FILE)}`\n⭐ Total Reputation: `{cnt(REP_FILE)}`\n👥 Member: `{i.guild.member_count}`",ephemeral=True)
        except Exception as e: log_error("MEGA20",e)
    @discord.ui.button(label="Ganti Teks Welcome",style=discord.ButtonStyle.secondary,emoji="✏️",custom_id="mega_welcome_text")
    async def b21(self,i,b):
        try: await i.response.send_modal(GantiWelcomeModal())
        except Exception as e: log_error("MEGA21",e)
    @discord.ui.button(label="Ganti Teks Promo",style=discord.ButtonStyle.secondary,emoji="✏️",custom_id="mega_promo_text")
    async def b22(self,i,b):
        try: await i.response.send_modal(GantiPromoModal())
        except Exception as e: log_error("MEGA22",e)
    @discord.ui.button(label="Reset Semua Config",style=discord.ButtonStyle.danger,emoji="⚠️",custom_id="mega_reset_cfg")
    async def b23(self,i,b):
        try: json.dump(CFG_DEFAULT,open(CFG_FILE,"w"),indent=2);await i.response.send_message("✅ Config di reset ke default!",ephemeral=True)
        except Exception as e: log_error("MEGA23",e)
# ===== MODALS PANEL MEGA =====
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
        try: c=load_cfg();c["banner"]=self.link.value.strip();save_cfg(c);await i.response.send_message(f"✅ Banner diganti!",ephemeral=True)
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
def make_topsultan_embed():
    e=discord.Embed(title=f"👑 TOP SULTAN • {CFG('shop_name')}",description="**Daftar Sultan Teratas!**\n\n🥇 **#1 -** ...\n🥈 **#2 -** ...\n🥉 **#3 -** ...\n\n-# *• Terima kasih sudah jadi sultan!*",color=PINK)
    if CFG("banner"): e.set_image(url=CFG("banner"))
    return e
# ===== COMMANDS =====
@bot.command(name="panel",aliases=["pengaturan","setting","settings","panel-mega"])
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
    try: await ctx.send(f"Pong! Bot nyala ✅ | Server: {ctx.guild.name} | Member: {ctx.guild.member_count}")
    except Exception as e: log_error("PING",e)
@bot.command(name="reset-pricelist")
async def reset_pl_cmd(ctx):
    try:
        if not is_admin_ctx(ctx): return await ctx.send("❌ Admin only!",delete_after=5)
        json.dump(PRICELIST_DEFAULT,open(PL_FILE,"w"),indent=2);await ctx.send("✅ Pricelist di reset!")
    except Exception as e: log_error("RESET",e)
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
@bot.event
async def on_ready():
    try:
        bot.add_view(TicketView());bot.add_view(TicketControlView());bot.add_view(MegaPanelView());bot.add_view(WelcomeView());bot.add_view(PricelistFallbackView())
        print(f"✅ Bot online sebagai {bot.user} | Server: {GUILD_ID}")
        try: synced=await bot.tree.sync(guild=GUILD);print(f"✅ Sync {len(synced)} slash ke server {GUILD_ID}!")
        except Exception as e: log_error("SYNC_GUILD",e);synced=await bot.tree.sync();print(f"✅ Sync global {len(synced)}!")
    except Exception as e: log_error("ON_READY",e)
if __name__=="__main__":
    try:
        if not TOKEN: print("❌ DISCORD_TOKEN GAK KETEMU!")
        else: print("🚀 MIPI STORE Bot Starting... Modern Mode ON!");bot.run(TOKEN)
    except Exception as e: log_error("BOT_RUN",e)
