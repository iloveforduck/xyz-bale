from typing import Union

import xyzbale_botapi
from ...objects import InviteLink


class CreateChatInviteLink:

    async def create_chat_invite_link(
            self: "xyzbale_botapi.Client",
            chat_id: Union[int, str]
    ) -> InviteLink:
        chat_id = await self.resolve_chat_id(chat_id)
        return await self.auto_execute("createChatInviteLink", locals())
