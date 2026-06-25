import discord
from discord.ext import commands
import random
from config import TOKEN

class Car:
    def __init__(self, merek, warna):
        self.merek = merek
        self.warna = warna

    def info(self):
        return f"🚗 Mobil Baru Dibuat! Merek: **{self.merek}**, Warna: **{self.warna}**."


intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix='!', intents=intents)

@client.event
async def on_ready():
    print(f'Kita telah login sebagai {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.attachments:
        for attachment in message.attachments:
            if attachment.content_type and attachment.content_type.startswith('image/'):
                await message.channel.send(f'Keren! Kamu mengirim gambar: {attachment.filename} 📸')
                return

    if message.content.startswith(client.command_prefix):
        await client.process_commands(message)
    else:
        # Echo handler (mengembalikan pesan yang sama jika bukan perintah)
        await message.channel.send(message.content)



@client.command()
async def about(ctx):
    """Menampilkan informasi tentang bot"""
    await ctx.send('Ini adalah echo-bot yang dibuat dengan pustaka discord.py!')

@client.command()
async def choose(ctx, *pilihan: str):
    """Memilih salah satu opsi acak yang diberikan pengguna"""
    if len(pilihan) < 2:
        await ctx.send('Berikan minimal 2 pilihan! Contoh: `!choose Bakso NasiGoreng`')
        return
    terpilih = random.choice(pilihan)
    await ctx.send(f'🤔 Aku memilih: **{terpilih}**!')

@client.command()
async def add(ctx, angka1: int, angka2: int):
    """Menambahkan dua angka bersamaan"""
    hasil = angka1 + angka2
    await ctx.send(f'🔢 Hasil dari {angka1} + {angka2} adalah **{hasil}**')

@client.command()
async def repeat(ctx, jumlah: int, *, pesan: str):
    """Mengulangi pesan yang diberikan beberapa kali (maksimal 5 kali agar tidak spam)"""
    if jumlah > 5:
        await ctx.send('⚠️ Maksimal pengulangan adalah 5 kali agar tidak terjadi spam!')
        return
    
    for _ in range(jumlah):
        await ctx.send(pesan)

@client.command()
async def car(ctx, merek: str, warna: str):
    """
    Ekstrak merek dan warna dari pesan, membuat instance objek dari 
    class Car, lalu mengirim informasinya via metode car.info()
    """
    mobil_baru = Car(merek, warna)
    await ctx.send(mobil_baru.info())


client.run(TOKEN)