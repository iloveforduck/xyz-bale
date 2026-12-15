import xyzbale_botapi
from ...objects import StickerSet


class GetStickerSet:

    async def get_sticker_set(
            self: "xyzbale_botapi.Client",
            name: str
    ) -> StickerSet:
        return await self.auto_execute("getStickerSet", locals())
