import xyzbale_botapi


class SetWebhook:

    async def set_webhook(
            self: "xyzbale_botapi.Client",
            url: str
    ) -> bool:
        return await self.auto_execute("setWebhook", locals())
