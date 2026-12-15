import xyzbale_botapi
from ...objects import WebhookInfo


class GetWebhookInfo:

    async def get_webhook_info(
            self: "xyzbale_botapi.Client"
    ) -> WebhookInfo:
        return await self.auto_execute("getWebhookInfo", locals())
