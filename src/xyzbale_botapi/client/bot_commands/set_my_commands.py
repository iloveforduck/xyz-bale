from typing import List

import xyzbale_botapi
from ...objects import BotCommand


class SetMyCommands:

    async def set_my_commands(
            self: "xyzbale_botapi.Client",
            commands: List[BotCommand]
    ) -> bool:
        return await self.auto_execute("setMyCommands", locals())
