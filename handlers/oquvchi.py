from aiogram import types, filters, Router
rt = Router()
@rt.message(filters.Command("oquvchi"))
async def oquvchi_hand(msg: types.Message):
    await msg.answer("qizlar, og`il bolalar")