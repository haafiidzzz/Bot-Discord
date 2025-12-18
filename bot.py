import discord
from discord.ext import commands
import random
import re
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot login sebagai {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    text = message.content.lower()

    def reply(arr):
        return message.channel.send(random.choice(arr))

    # ====== FITUR KHUSUS: TOKOH ======
    if "hafidz ulum" in text:
        return await message.channel.send("Oalah Hafidz Ulum... Tau banget! Dia kan anak paling ganteng di dunia itu kan? 😎🔥")
    
    elif "hasan" in text:
        return await message.channel.send("Oh Hasan... Yang bakal jadi maba ITS selamanya itu ta? 🎓🤣")

    # ====== FITUR HITUNG ======
    calc_match = re.search(r'(\d+\.?\d*)\s*([\+\-\*/])\s*(\d+\.?\d*)', text)
    if calc_match:
        num1 = float(calc_match.group(1))
        operator = calc_match.group(2)
        num2 = float(calc_match.group(3))
        
        if operator == '+': hasil = num1 + num2
        elif operator == '-': hasil = num1 - num2
        elif operator == '*': hasil = num1 * num2
        elif operator == '/': 
            hasil = num1 / num2 if num2 != 0 else "Gak bisa bagi nol dong 😑"
        
        if isinstance(hasil, float) and hasil.is_integer():
            hasil = int(hasil)

        return await message.channel.send(f"Hasilnya adalah: **{hasil}** 🧮")

    # ====== CHAT BIASA ======
    if any(k in text for k in ["halo", "hai", "hi", "bro", "woi", "oy", "bang"]):
        await reply(["Halo 👋", "Hai juga 😄", "Yoo ada apa?", "Woi 😎"])

    elif any(k in text for k in ["apa kabar", "kabar", "gimana", "lagi apa"]):
        await reply(["Baik dong 😁 kamu gimana?", "Lagi santai, kamu?", "Masih hidup aman 😅"])

    elif any(k in text for k in ["capek", "lelah", "pusing", "stress", "mumet"]):
        await reply(["Wajar sih 😴 istirahat dulu", "Jangan dipaksain bro", "Tarik napas dulu 😮‍💨"])

    elif any(k in text for k in ["wkwk", "lol", "haha", "awok", "😂"]):
        await reply(["Wkwkw 😂", "Ngakak juga gue", "Bisa aja lu 😂"])

    elif any(k in text for k in ["anjir", "anjing", "bangsat", "tai"]):
        await reply(["Santai bro 😅", "Waduh emosian", "Tenang dulu 😌"])

    elif any(k in text for k in ["lu siapa", "kamu siapa", "bot apa", "ai"]):
        await message.channel.send("Gue bot rule-based 🤖 pura-pura AI biar keliatan pinter 😎")

    else:
        if not text.startswith("!"):
            await reply(["Hmm bisa jadi 🤔", "Ohh gitu ya", "Lanjut 👀", "Gue nangkep dikit sih 😅"])

    await bot.process_commands(message)

bot.run(TOKEN)