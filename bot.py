import asyncio
import logging
import sys
from utils import TOKEN, avg_value

from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardButton, CallbackQuery, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardMarkup

# All handlers should be attached to the Router (or Dispatcher)

dp = Dispatcher()
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

builder = InlineKeyboardBuilder()
builder.row(InlineKeyboardButton(text="Посмотреть график изменения курса", callback_data="rate_chart"))
builder.row(InlineKeyboardButton(text="Узнать среднюю стоимость Bitcoin на дату", callback_data="avg_value"))

@dp.callback_query(F.data == "rate_chart")
async def rate_chart(callback: CallbackQuery):
    photo = FSInputFile("images/chart.jpg")
    await callback.message.answer("Прим. автора: была идея генерации картинки с графиком из plotly, к сожалению, есть подтверждение бага с версиями plotly-6.3.0 и kaleido-1.1.0 - подписи оси Х превращаются в epoch (пруф - https://github.com/plotly/Kaleido/issues/392)")
    await callback.message.answer_photo(photo)

@dp.callback_query(F.data == "avg_value")
async def average_value(callback: CallbackQuery):
    await callback.message.answer("Пожалуйста, введите необходимую дату в формате dd.MM.yyyy (например 04.09.2025)")
    @dp.message()
    async def avg_handler(message: Message):
        try:
            await message.answer(avg_value(message.text))
        except IndexError:
            await message.answer("Неверный формат даты")




@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        f"Привет! Я бот Ашота Антоняна. У меня есть данные по курсу Bitcoin с 04.09 по 18.09. Пожалуйста, используйте кнопки ниже.",
        reply_markup=builder.as_markup())


async def main() -> None:
    # Initialize Bot instance with default bot properties which will be passed to all API calls
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    # And the run events dispatching
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
