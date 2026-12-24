import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiohttp import web
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 1931021418
bot = Bot(token=TOKEN)
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Mahsulotlar")],
        [KeyboardButton(text="Buyurtma berish")],
        [KeyboardButton(text="Aloqa")]
    ],
    resize_keyboard=True
)

products = {
    "Non": 4000,
    "Sut": 12000,
    "Tuxum": 18000,
    "Guruch": 18000,
    "Yog": 25000
}
pending_orders ={}
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum!\n"
        "MUHAMMAD MARKET ga xush kelibsiz!",
        reply_markup=menu
    )

@dp.message(F.text == "Mahsulotlar")
async def show_products(message: Message):
    text = "MAHSULOTLAR:\n\n"
    for name, price in products.items():
        text += f"{name} - {price} som\n"
    await message.answer(text)

@dp.message(F.text == "Buyurtma berish")
async def order(message: Message):
    pending_orders[message.from_user.id] = {"step": "order"}
    await message.answer(
        "Buyurtmangizni yozing.\n"
        "Masalan: Non 2 ta, Sut 1 ta."
    )  

@dp.message(F.text == "Aloqa")
async def contact(message: Message):
    await message.answer("MUHAMMAD MARKET\nBuyurtmalar uchun shu yerga yozing.")
@dp.message()
async def other(message: Message):
    user_id = message.from_user.id
    data = pending_orders.get(user_id)

    if not data:
        return

    if data["step"] == "order":
        data["order"] = message.text
        data["step"] = "phone"
        await message.answer("Telefon raqamingizni yozing:")
        
    elif data["step"] == "phone":
        data["phone"] = message.text
        data["step"] = "address"
        await message.answer(
    "Yetkazib berish manzilingizni yuboring.\n"
    "1. Lokatsiya yuboring.\n"
    "2. Yoki ko'cha va uy raqamingizni yozing."
        )

        elif data["step"] == "address":
        if message.location:
            lat = message.location.latitude
            lon = message.location.longitude
            data["address"] = f"Lokatsiya: https://maps.google.com/?q={lat},{lon}"
        else:
                data["address"] = message.text

        await bot.send_message(
            ADMIN_ID,
            f"YANGI BUYURTMA!\n"
            f"Mijoz: {message.from_user.full_name}\n"
            f"Telegram ID: {user_id}\n"
            f"Buyurtma: {data['order']}\n"
            f"Telefon: {data['phone']}\n"
            f"Manzil: {data['address']}"
        )

        del pending_orders[user_id]

        await message.answer(
            "Buyurtmangiz qabul qilindi!\n"
            "Yetkazib berish:\n"
            "200 000 so'mdan kam - 10 000 so'm.\n"
            "200 000 so'm va undan yuqori - bepul."
        )

async def health(request):
    return web.Response(text="Muhammad Market ishlayapti")

async def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan")

    app = web.Application()
    app.router.add_get("/", health)

    runner = web.AppRunner(app)
    await runner.setup()

    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
