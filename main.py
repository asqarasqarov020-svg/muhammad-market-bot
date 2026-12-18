import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛒 Mahsulotlar")],
        [KeyboardButton(text="📦 Buyurtma berish")],
        [KeyboardButton(text="☎️ Aloqa")]
    ],
    resize_keyboard=True
)

products = {
    "🍞 Non": 4000,
    "🥛 Sut": 12000,
    "🥚 Tuxum": 18000,
    "🍚 Guruch": 18000,
    "🛢 Yog‘": 25000
}

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum!\n"
        "MUHAMMAD MARKET ga xush kelibsiz! 🛍",
        reply_markup=menu
    )

@dp.message(F.text == "🛒 Mahsulotlar")
async def show_products(message: Message):
    text = "🛒 MAHSULOTLAR:\n\n"
    for name, price in products.items():
        text += f"{name} — {price:,} so'm\n"
    text += "\nBuyurtma uchun mahsulot nomlarini yozing."
    await message.answer(text)

@dp.message(F.text == "📦 Buyurtma berish")
async def order(message: Message):
    await message.answer(
        "Buyurtmangizni yozing.\n"
        "Masalan: Non 2 ta, Sut 1 ta."
    )

@dp.message(F.text == "☎️ Aloqa")
async def contact(message: Message):
    await message.answer("MUHAMMAD MARKET\nBuyurtmalar uchun shu botdan foydalaning.")

@dp.message()
async def other(message: Message):
    await message.answer(
        "Buyurtmangiz qabul qilindi!\n"
        "Yetkazib berish:\n"
        "200 000 so'mdan kam — 10 000 so'm.\n"
        "200 000 so'm va undan yuqori — bepul."
    )

async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan")
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())
