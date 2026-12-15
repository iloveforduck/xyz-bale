import xyzbale_botapi


class DeleteStickerFromSet:

    async def delete_sticker_from_set(
            self: "xyzbale_botapi.Client",
            sticker: str
    ) -> bool:
        return await self.auto_execute("deleteStickerToSet", locals())
