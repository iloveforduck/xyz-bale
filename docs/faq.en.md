# ❓ FAQ

Answers to common questions and key points about developing with **XyzBale**.

---

### 1. How is XyzBale different from other Bale libraries?
Many existing libraries are just a thin layer over the official Bot API, or over the raw RPC protocol, requiring you to wire up methods and build requests by hand. XyzBale instead offers:
- **Zero-RPC:** every bit of network protocol is hidden behind clean Pythonic methods (`send_message`, `edit_message`, `get_dialogs`).
- **Active Record:** `Message`, `Chat`, and `User` objects carry their own action methods (`msg.reply()`, `msg.delete()`).
- **Full support for both real accounts and bots:** manage token-based bots and personal-account userbots alike.
- **Dual event system:** simultaneous support for both the **Telethon** and **Pyrogram** conventions.

---

### 2. Do I need to enter an SMS code on every run?
No. After one successful login, the library stores the authenticated session under `sessions/` with locked-down `0600` permissions. On later runs, passing the same session name (`Client("my_session")`) logs you straight in.
If you're already signed in to `web.bale.ai` in Firefox, `Client.from_firefox()` logs you in without an SMS code at all.

---

### 3. How do I run several clients at once?
Give each client its own session name and run their tasks with `asyncio.gather`:

```python
import asyncio
from xyz_bale_core import Client

async def run_bot(name: str):
    async with Client(name) as client:
        me = await client.get_me()
        print(f"Client {name} connected as: {me.name}")

async def main():
    await asyncio.gather(
        run_bot("client_1"),
        run_bot("client_2")
    )

asyncio.run(main())
```

---

### 4. What is `ClientStateError` and when does it happen?
It's raised when the client tries a server-dependent operation before connecting, or when the session has expired. Always make sure you're calling into the client inside an `async with client:` block, or after `await client.connect()`.

---

### 5. Can I still use the old RPC-based code?
Yes. All legacy code and the `client.rpc(...)` / `client.invoke(...)` methods remain 100% intact and backward-compatible — but for clean code, using the new high-level typed methods is strongly recommended.
