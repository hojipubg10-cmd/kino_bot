from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton,InlineKeyboardMarkup


def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🎬 Kinolar",
                    style="success"
                               ),
                KeyboardButton(
                    text="💡 Kino qoshish",
                    style="primary"
                    ),
            ],
            [
                KeyboardButton(
                    text="ℹ️ Biz haqimizda",
                    style="danger"
                    ),
            ]
        ],
        resize_keyboard=True
    )

def film_keyboard ():
    return InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text = "DACHA 🏡",
                callback_data = "dacha",
                style="danger"
            )
        ],
        [
            InlineKeyboardButton(
                text = "SPIDER MAN 🕷️",
                callback_data = "sip",
                style="primary"
            )
        ],
        [
            InlineKeyboardButton(
                text = "PATRICK JANE 🧠",
                callback_data = "rux",
                style="success"
            )
        ],
        [
            InlineKeyboardButton(
                text = "Boshqalari 🔎",
                callback_data = "yana",
                url="https://t.me/KINO_UZ_X"
                        )
        ]
    ],
    resize_keyboard=True
)