from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("rang"))
async def rang_hand(msg: types.Message):
    await msg.answer("qizil ko`k")