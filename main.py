import asyncio
import os

from aiogram import Bot, Dispatcher, Router , F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from keyboards import main_keyboard , film_keyboard
from text import DACHA, SPIDER_MAN, PATRICK_JANE



TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)

dp = Dispatcher()

router = Router()


@router.callback_query(F.data == "dacha")
async def films(callback: CallbackQuery):
    await callback.message.answer_photo(
        photo="https://imageupload.io/f/Yd7vZe7E.jpg",
        caption=DACHA
    )
    await callback.answer()

@router.callback_query(F.data == "sip")
async def films(callback: CallbackQuery):
    await callback.message.answer_photo(
        photo="https://imageupload.io/f/8jZHofVX.png",
        caption=SPIDER_MAN
    )
    await callback.answer()


@router.callback_query(F.data == "rux")
async def films(callback: CallbackQuery):
    await callback.message.answer_photo(
        photo="https://imageupload.io/f/8KEXwuXm.jpg",
        caption=PATRICK_JANE
    )
    await callback.answer()


@router.message(CommandStart())
async def start_handler(message: Message):
    mention = message.from_user.first_name

    await message.answer(
        f"Assalomu alaykum {mention} 👋\n\n"
        "Sizga qanday yordam bera olaman? 😊",
        reply_markup=main_keyboard()
    )


@router.message(F.text == "🎬 Kinolar")
async def film(message: Message):
    await message.answer_photo(
        photo="https://imageupload.io/f/cvjEs0rC.jpg",
        caption="Kinoni tanlang👇🏻",
        reply_markup=film_keyboard()
    )



@router.message(F.text == "ℹ️ Biz haqimizda")
async def about_handler(message: Message):
    await message.answer_photo(
        photo="https://telegram.org.ru/19564-kino-bot-2022.html",
        caption=(
            "ℹ️ Biz haqimizda\n\n"
            "🎬 Bu bot kinolar haqida ma'lumot beradi.\n\n"
            "📞 Telefon: +998 99 333 00 11\n"
            "📱 Telegram: @hojikino\n"
            "📸 Instagram: @uzkino"
        ),
        reply_markup=main_keyboard()
    )

@router.message(F.text == "💡 Kino qoshish")
async def qoshish (message: Message):
    await message.answer_photo(
            photo="https://imageupload.io/f/lBethunK.jpg",
            caption=(
                "💡 Kino qoshish\n\n"
                "🎬 Agar film qoshmoqchi bolsangiz 🙃\n"
                "📞 Adminga murojat qilishingiz mumkun 😊\n"
                "📱 Telegram: ➡️ @Cybersecurity_jr\n"
            ),
            reply_markup=main_keyboard()
        )
    
@router.message()
async def allmassages(message:Message):
    await message.reply("Kechirasiz sizga qanday yordam bera olaman 🧐",
        reply_markup=main_keyboard()
        )



async def main():
    print("bot ishga tushdi!")

    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())