import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart

BOT_TOKEN = "8321480158:AAHSx4boSFmRUG9utvySwr8EHBBqcsLcGf4"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

user_data = {}

@dp.message(CommandStart())
async  def start(message: types.Message):
    await message.answer("Salom! 😊\nNikingizni yozing:")
    user_data[message.from_user.id] = {"step" : 1}

@dp.message(F.text)
async def get_info(message: types.Message):
    uid = message.from_user.id

    if uid not in user_data:
        return await message.answer("Iltimos/start bosing")

    step = user_data[uid]["step"]

    if step == 1:
        user_data[uid]["nik"] = message.text
        user_data[uid]["step"] = 2
        return await message.answer("id yindi kirik nax: ")

    if step == 2:
        user_data[uid]["id"] = message.text
        user_data[uid]["step"] = 3
        return await message.answer("Komanda nomini kiriting masalan(...Family, Esports, Team: ")

    if step == 3:
        user_data[uid]["kom"] = message.text
        user_data[uid]["step"] = 3

        code = "9133421"
        user_data[uid]["code"] = code

        await message.answer(
            f"✅ Rahmat!\n"
            f"Quydagi ma`lumotlar qabul qilindi:\n\n"
            f"nik: {user_data[uid]['nik']}\n"
            f"id: {user_data[uid]['id']}\n"
            f"kamanda nomi: {user_data[uid]['kom']}\n\n"
            f"sizning tasdiqlash kodingiz: <b>{code}</b>",
            parse_mode="HTML"
        )
        return None
    return None