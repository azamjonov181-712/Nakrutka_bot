from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import config, db
from keyboards import main_menu

bot = Bot(token=config.TOKEN)
dp = Dispatcher(bot)

# START
@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    db.add_user(msg.from_user.id)
    await msg.answer("👋 Xush kelibsiz!", reply_markup=main_menu())

# BALANS
@dp.message_handler(lambda m: m.text == "💰 Balans")
async def balans(msg: types.Message):
    bal = db.get_balans(msg.from_user.id)
    await msg.answer(f"💰 Balans: {bal} so‘m")

# REFERAL
@dp.message_handler(lambda m: m.text == "💸 Pul ishlash")
async def ref(msg: types.Message):
    link = f"https://t.me/yourbot?start={msg.from_user.id}"
    await msg.answer(f"👥 Sizning referal link:\n{link}\n\nHar bir odam uchun {config.REF_BONUS} so‘m")

# BUYURTMA MISOL
@dp.message_handler(lambda m: m.text == "📌 Xizmatlar")
async def xizmat(msg: types.Message):
    await msg.answer("📱 Telegram xizmat tanlandi\n\nNechta obunachi kerak? (10-1000)")

@dp.message_handler(lambda m: m.text.isdigit())
async def order(msg: types.Message):
    amount = int(msg.text)

    db.create_order(msg.from_user.id, "telegram_sub", amount)

    # ADMINGA YUBORISH
    await bot.send_message(config.ADMIN_ID,
        f"📥 Yangi buyurtma!\n\nUser: {msg.from_user.id}\nXizmat: Telegram obuna\nSoni: {amount}")

    await msg.answer("✅ Buyurtma qabul qilindi!")

# ADMIN
@dp.message_handler(lambda m: m.text == "👨‍💻 Admin")
async def admin(msg: types.Message):
    await msg.answer("📩 Admin: @azamjonov_m")

# BOT HAQIDA
@dp.message_handler(lambda m: m.text == "ℹ️ Bot haqida")
async def about(msg: types.Message):
    await msg.answer("""
🤖 PRO SMM BOT

🚀 Xizmatlar:
📈 Obunachi
❤️ Like
👁 Prasmotr

💸 Referal tizim
🎁 Tekin bonus
⚡ Tez va sifatli xizmat

Admin: @azamjonov_m
""")

if __name__ == "__main__":
    executor.start_polling(dp)