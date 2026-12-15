import xyzbale_botapi


class DeleteMyCommands:

    async def delete_my_commands(
            self: "xyzbale_botapi.Client"
    ) -> bool:
        return await self.auto_execute("deleteMyCommands", locals())
