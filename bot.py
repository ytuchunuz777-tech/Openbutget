# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Kerakli kutubxonalarni import qilish
# Netlify bu kutubxonalarni avtomatik o'rnatmaydi, shuning uchun ularni
# loyiha sozlamalarida ko'rsatish kerak bo'ladi.
# -----------------------------------------------------------------------------
import os
import json
import asyncio
from aiogram import Bot, Dispatcher, types

# -----------------------------------------------------------------------------
# Asosiy sozlamalar (BU YERGA TEGILMAYDI)
# Barcha maxfiy ma'lumotlar Netlify saytining o'zidan kiritiladi.
# -----------------------------------------------------------------------------
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8195060008:AAEuhwDbdwIl1qujqKfZ6sUW6tcGcs6C7XY")
ADMINS_STR = os.environ.get("ADMINS", "6493383873")

# Admin ID'larini string'dan integer ro'yxatiga o'tkazish
try:
    ADMINS = [int(admin_id.strip()) for admin_id in ADMINS_STR.split(',')]
except (ValueError, AttributeError):
    ADMINS = []

# Bot va Dispatcher obyektlarini yaratish
bot = Bot(token=BOT_TOKEN, parse_mode=types.ParseMode.HTML)
dp = Dispatcher(bot)

# -----------------------------------------------------------------------------
# Bot funksiyalari (Handler'lar)
# Original kodingizdagi barcha funksiyalarni shu yerga qo'yishingiz mumkin.
# -----------------------------------------------------------------------------

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    """
    /start buyrug'iga javob beradi.
    """
    await message.reply("Salom!")

@dp.message_handler(commands=['help'])
async def send_help(message: types.Message):
    """
    /help buyrug'iga javob beradi.
    """
    await message.reply("Bu yordam menyusi.")

@dp.message_handler(commands=['panel'], user_id=ADMINS)
async def show_admin_panel(message: types.Message):
    """
    Faqat adminlar uchun /panel buyrug'iga javob beradi.
    """
    user_id = message.from_user.id
    await message.reply(f"Salom, Admin (ID: {user_id})! Siz admin panelidasiz.")

@dp.message_handler()
async def echo_message(message: types.Message):
    """
    Har qanday boshqa matnli xabarga aks-sado qaytaradi.
    """
    await message.answer(f"Siz yubordingiz: {message.text}")

# -----------------------------------------------------------------------------
# Netlify uchun Webhook funksiyasi (ASOSIY QISM)
# Bu qism Telegram'dan kelgan so'rovlarni qabul qilib, botga uzatadi.
# -----------------------------------------------------------------------------

async def process_event(event):
    """
    Asinxron ravishda Telegram so'rovini qayta ishlaydi.
    """
    update_data = json.loads(event['body'])
    update = types.Update(**update_data)
    await dp.process_update(update)

def handler(event, context):
    """
    Netlify'ning asosiy kirish nuqtasi. Har bir so'rov shu funksiyani chaqiradi.
    """
    # Asinxron funksiyani ishga tushirish va natijasini kutish
    loop = asyncio.get_event_loop()
    loop.run_until_complete(process_event(event))
    
    # Telegramga muvaffaqiyatli javob qaytarish
    return {'statusCode': 200, 'body': 'ok'}

