from typing import Union

import xyzbale_botapi


class EditForumTopic:

    async def edit_forum_topic(
            self: "xyzbale_botapi.Client",
            chat_id: Union[int, str],
            message_thread_id: int,
            name: str
    ) -> bool:
        chat_id = await self.resolve_chat_id(chat_id)
        return await self.auto_execute("editForumTopic", locals())
