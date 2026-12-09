from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("oqituvchi"))
async def mashina_hand(msg: types.Message):
    await msg.answer("matematika, ona tili")
