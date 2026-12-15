import xyzbale_botapi


class AnswerPreCheckoutQuery:

    async def answer_pre_checkout_query(
            self: "xyzbale_botapi.Client",
            pre_checkout_query_id: str,
            ok: bool = True,
            error_message: str = None
    ) -> bool:
        return await self.auto_execute("answerPreCheckoutQuery", locals())
