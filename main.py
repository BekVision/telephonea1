from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, LabeledPrice, PreCheckoutQuery
from aiogram.filters import Command
import asyncio

BOT_TOKEN = "8392048992:AAF7r9FT35uNNdl06R47LJ5r4Cf1rfujWvs"
PROVIDER_TOKEN = "398062629:TEST:999999999_F91D8F69C042267444B74CC0B3C747757EB0E065"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("buy"))
async def buy(message: Message):
    prices = [LabeledPrice(label="Test product", amount=10000)]
    await bot.send_invoice(
        chat_id=message.chat.id,
        title="Test invoice",
        description="Just test",
        payload="order_1",
        provider_token=PROVIDER_TOKEN,
        currency="UZS",
        prices=prices,
        start_parameter="test-pay"
    )

@dp.pre_checkout_query()
async def pre_checkout(pre_checkout_q: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_q.id, ok=True)

@dp.message(F.successful_payment)
async def successful_payment(message: Message):
    sp = message.successful_payment
    await message.answer(
        f"✅ Paid!\nCurrency: {sp.currency}\nAmount: {sp.total_amount}\nPayload: {sp.invoice_payload}"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
