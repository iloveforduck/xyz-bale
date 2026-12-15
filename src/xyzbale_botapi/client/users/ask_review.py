from typing import Union

import xyzbale_botapi


class AskReview:

    async def ask_review(
            self: "xyzbale_botapi.Client",
            user_id: Union[int, str],
            delay_seconds: int = 0
    ) -> bool:
        user_id = await self.resolve_chat_id(user_id)
        return await self.auto_execute("askReview", locals())
