import discord
from discord.ext import commands
import os, asyncio
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp

VOICE_CHANNEL_ID = int(os.getenv("VOICE_CHANNEL_ID", "0"))
SPOTIFY_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

sp = None
if SPOTIFY_ID and SPOTIFY_SECRET:
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id=SPOTIFY_ID, client_secret=SPOTIFY_SECRET))
    except Exception as e:
        print(f"Spotify init gagal: {e}")

ydl_opts = {
    'format': 'bestaudio/best',
    'quiet': True,
    'noplaylist': True,
    'default_search': 'ytsearch',
    'extract_flat': False,
    'no_warnings': True,
}

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queue = []
        self.current = None
        self.vc = None

    @commands.Cog.listener()
    async def on_ready(self):
        await asyncio.sleep(3)
        if VOICE_CHANNEL_ID == 0:
            print("VOICE_CHANNEL_ID belum di set!")
            return
        try:
            channel = self.bot.get_channel(VOICE_CHANNEL_ID)
            if channel is None:
                channel = await self.bot.fetch_channel(VOICE_CHANNEL_ID)
            if channel:
                # Kalo udah ada vc, disconnect dulu biar gak double
                if self.vc and self.vc.is_connected():
                    return
                self.vc = await channel.connect(self_deaf=False, self_mute=False)
                print(f"✅ AFK nongkrong di #{channel.name}")
        except Exception as e:
            print(f"AFK gagal: {e}")

    async def play_next(self, ctx):
        if not self.queue:
            self.current = None
            return
        url, title = self.queue.pop(0)
        self.current = title
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(f"ytsearch1:{url}", download=False)
                audio_url = info['entries'][0]['url']
            source = discord.FFmpegPCMAudio(audio_url, before_options='-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', options='-vn')
            self.vc.play(source, after=lambda e: asyncio.run_coroutine_threadsafe(self.play_next(ctx), self.bot.loop))
            await ctx.send(f"🎶 Lagi muter: **{title}**")
        except Exception as e:
            print(f"Play error: {e}")
            await ctx.send("❌ Gagal muter, skip ke lagu berikut...")
            await self.play_next(ctx)

    @commands.command(name="play")
    async def play(self, ctx, *, query=None):
        if not query:
            return await ctx.send("Mau muter apa? Contoh: `!play https://open.spotify.com/track/xxx` / `!play dj snake`")
        if not self.vc or not self.vc.is_connected():
            if not ctx.author.voice:
                return await ctx.send("Join voice dulu bro!")
            self.vc = await ctx.author.voice.channel.connect(self_deaf=False, self_mute=False)
        title_search = query
        if "spotify.com" in query and sp:
            try:
                if "/track/" in query:
                    track_id = query.split("/track/")[1].split("?")[0].split("/")[0]
                    track = sp.track(track_id)
                    title_search = f"{track['name']} {track['artists'][0]['name']}"
                    await ctx.send(f"✅ Spotify ketemu: **{track['name']}** - {track['artists'][0]['name']}")
                elif "/playlist/" in query:
                    pid = query.split("/playlist/")[1].split("?")[0].split("/")[0]
                    results = sp.playlist_tracks(pid, limit=30)
                    count = 0
                    for item in results['items']:
                        t = item['track']
                        if t:
                            self.queue.append((f"{t['name']} {t['artists'][0]['name']}", f"{t['name']} - {t['artists'][0]['name']}"))
                            count += 1
                    await ctx.send(f"✅ Playlist Spotify ditambahin! {count} lagu!")
                    if not self.vc.is_playing():
                        await self.play_next(ctx)
                    return
                elif "/album/" in query:
                    aid = query.split("/album/")[1].split("?")[0].split("/")[0]
                    results = sp.album_tracks(aid, limit=30)
                    count = 0
                    for t in results['items']:
                        self.queue.append((f"{t['name']} {t['artists'][0]['name']}", f"{t['name']} - {t['artists'][0]['name']}"))
                        count += 1
                    await ctx.send(f"✅ Album Spotify ditambahin! {count} lagu!")
                    if not self.vc.is_playing():
                        await self.play_next(ctx)
                    return
            except Exception as e:
                print(e)
                return await ctx.send("❌ Link Spotify gak ketemu / Spotify API belum disetting!")
        elif "youtube.com" in query or "youtu.be" in query or "music.youtube.com" in query:
            return await ctx.send("❌ YouTube udah dimatiin! Pake link Spotify aja ya!")
        self.queue.append((title_search, title_search))
        await ctx.send(f"✅ Ditambahin ke antrian: **{title_search}**")
        if not self.vc.is_playing():
            await self.play_next(ctx)

    @commands.command(name="skip")
    async def skip(self, ctx):
        if self.vc and self.vc.is_playing():
            self.vc.stop()
            await ctx.send("⏭️ Di-skip!")
        else:
            await ctx.send("Gak ada lagu yang muter!")

    @commands.command(name="stop")
    async def stop(self, ctx):
        self.queue.clear()
        if self.vc and self.vc.is_playing():
            self.vc.stop()
        await ctx.send("⏹️ Musik berhenti, bot tetep nongkrong di voice!")

    @commands.command(name="queue")
    async def queue_cmd(self, ctx):
        if not self.queue and not self.current:
            return await ctx.send("Antrian kosong!")
        txt = f"🎶 **Now Playing:** {self.current}\n\n"
        for i, (u, t) in enumerate(self.queue[:10], 1):
            txt += f"{i}. {t}\n"
        await ctx.send(txt)

    @commands.command(name="join")
    async def join(self, ctx):
        if ctx.author.voice:
            if self.vc and self.vc.is_connected():
                await self.vc.move_to(ctx.author.voice.channel)
            else:
                self.vc = await ctx.author.voice.channel.connect(self_deaf=False, self_mute=False)
            await ctx.send(f"✅ Join ke {ctx.author.voice.channel.name}!")
        else:
            await ctx.send("Join voice dulu!")

async def setup(bot):
    await bot.add_cog(Music(bot))
