from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("mashina"))
async def mashina_hand(msg: types.Message):
    await msg.answer("qizil", "oq", "qora", "ko`k")