from typing import List

import xyzbale_botapi
from ...objects import BotCommand


class GetMyCommands:

    async def get_my_commands(
            self: "xyzbale_botapi.Client"
    ) -> List[BotCommand]:
        return await self.auto_execute("getMyCommands", locals())
