import xyzbale_botapi
try:
    from xyzbale_botapi.proto import requests
except ImportError:
    pass


class RefreshToken:

    async def refresh_token(
            self: "xyzbale_botapi.Client"
    ) -> str:
        result = await self.execute(requests.GetJWTToken())
        self.save_session(result.jwt.value)
        return result.jwt.value
