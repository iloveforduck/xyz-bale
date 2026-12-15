from typing import List

import xyzbale_botapi
from ...objects import Update


class GetUpdates:

    async def get_updates(
            self: "xyzbale_botapi.Client",
            offset: int = None,
            limit: int = None
    ) -> List[Update]:
        return await self.auto_execute("getUpdates", locals())
