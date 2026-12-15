import xyzbale_botapi


class DeleteWebhook:

    async def delete_webhook(
            self: "xyzbale_botapi.Client"
    ) -> bool:
        return await self.auto_execute("deleteWebhook", locals())
