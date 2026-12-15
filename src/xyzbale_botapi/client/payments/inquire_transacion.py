import xyzbale_botapi
from ...objects import Transaction


class InquireTransaction:

    async def inquire_transaction(
            self: "xyzbale_botapi.Client",
            transaction_id: str
    ) -> Transaction:
        return await self.auto_execute("inquireTransaction", locals())
