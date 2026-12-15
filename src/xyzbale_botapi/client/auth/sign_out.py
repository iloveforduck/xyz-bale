import xyzbale_botapi
try:
    from xyzbale_botapi.proto import requests
except ImportError:
    pass


class SignOut:

    async def sign_out(
            self: "xyzbale_botapi.Client"
    ):
        await self.execute(requests.SignOut())
