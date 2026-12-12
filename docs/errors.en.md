# ⚠️ Errors & Exceptions

**XyzBale** has a structured, typed error-handling system so your scripts and bots don't crash on network hiccups, permission errors, or server rate limits — and can handle them gracefully instead.

---

## 1. Exception class hierarchy

```mermaid
graph TD
  Base["Exception"] --> BE["BaleError (package base class)"]
  BE --> AE["AuthenticationError (login/token error)"]
  BE --> CE["ClientStateError (state/call-order error)"]
  BE --> RE["BaleRpcError (error returned by the Bale server)"]
```

| Exception class | When it occurs | Key attributes |
| :--- | :--- | :--- |
| `BaleError` | Root class for every error raised by this library | `args`, `message` |
| `AuthenticationError` | Invalid JWT token, wrong SMS code, or wrong 2-step password | `message` |
| `ClientStateError` | Calling a method before `connect`, or no active session | `message` |
| `BaleRpcError` | An error returned directly by the Bale server | `code`, `message`, `reason`, `details` |

---

## 2. Standard Bale server error codes (`RpcStatus`)

Bale's servers use standard gRPC status codes in their response packets:

| Code | Status name | Meaning / cause | Suggested fix |
| :---: | :--- | :--- | :--- |
| `3` | `INVALID_ARGUMENT` | A sent argument is invalid (e.g. empty text or a bad id) | Fix the method's parameters / input format. |
| `5` | `NOT_FOUND` | The requested user, chat, or message doesn't exist | Verify the id or username is correct. |
| `7` | `PERMISSION_DENIED` | Your account lacks the permission needed (e.g. not an admin) | Check your access level / group permissions. |
| `8` | `RESOURCE_EXHAUSTED` | Rate limit / flood control | Add a delay (`asyncio.sleep`). |
| `14` | `UNAVAILABLE` | Server temporarily unavailable, or a network timeout | Retry after a few seconds with a backoff strategy. |
| `16` | `UNAUTHENTICATED` | The session has expired or been revoked | Log in again or obtain a fresh token. |

---

## 3. Robust error-handling examples

### Handling client state and server RPC errors
```python
import asyncio
from xyz_bale_core import Client
from xyz_bale_core.errors import BaleRpcError, ClientStateError, RpcStatus

async def main():
    async with Client.from_firefox() as client:
        try:
            # attempt to message an invalid chat
            await client.send_message("invalid_chat_username", "Hi!")
        except BaleRpcError as e:
            if e.code == RpcStatus.NOT_FOUND:
                print("❌ No user matching that identifier was found!")
            elif e.code == RpcStatus.RESOURCE_EXHAUSTED:
                print("⚠️ Rate limited! Waiting 10 seconds...")
                await asyncio.sleep(10)
            else:
                print(f"Bale server error ({e.code}): {e.message}")
        except ClientStateError:
            print("Client state error; you must connect first!")

asyncio.run(main())
```
