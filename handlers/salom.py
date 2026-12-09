from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("salom"))
async def salom_hand(msg: types.Message):
    await msg.answer("qales")
