from typing import Union

import xyzbale_botapi


class LeaveChat:

    async def leave_chat(
            self: "xyzbale_botapi.Client",
            chat_id: Union[int, str]
    ) -> bool:
        chat_id = await self.resolve_chat_id(chat_id)

        if self.is_userbot():
            from xyzbale_botapi.proto import requests, structs
            return await self.execute(requests.LeaveGroup(
                group_peer=structs.GroupOutPeer(group_id=chat_id.peer_id, access_hash=1),
                rid=self.ws_connection.create_rid(),
                make_orphan=False
            ))

        return await self.auto_execute("leaveChat", locals())
