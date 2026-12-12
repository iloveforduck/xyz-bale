# 🚀 Installation & Authentication

**XyzBale** is the fastest and most flexible Python framework for the Bale messenger, with full support for both real user accounts (userbot) and bots.

---

## 1. Requirements & installation

You need Python **3.10 or later**.

```bash
# install with pip
pip install xyz-bale

# or with uv (much faster)
uv pip install xyz-bale
```

---

## 2. Authentication methods

Several secure, convenient ways to connect to Bale's servers are supported:

### Method 1: Phone number + verification code (default)
Give any session name you like. If no prior session exists, the library asks for your phone number and the SMS verification code in the terminal, then saves the session data with locked-down permissions (`0600`):

```python
import asyncio
from xyz_bale_core import Client

async def main():
    async with Client("my_account") as client:
        me = await client.get_me()
        print(f"Welcome: {me.name} (@{me.username})")

asyncio.run(main())
```

---

### Method 2: Instant Firefox session sync (local environment)
If you're already logged into the Bale web app (`web.bale.ai`) in Firefox on this machine, you don't need a fresh SMS code. Just use the `from_firefox()` helper:

```python
import asyncio
from xyz_bale_core import Client

async def main():
    # extracts the session directly and automatically from your Firefox cookies
    async with Client.from_firefox() as client:
        me = await client.get_me()
        print(f"Logged in successfully as: {me.name}")

asyncio.run(main())
```

---

### Method 3: Direct login with a JWT token or session string
If you already have a Bale access token (`access_token`) or a saved session string:

```python
from xyz_bale_core import Client

# connect via a web JWT access token
client = Client.from_jwt("YOUR_JWT_ACCESS_TOKEN", user_id=2065995342)

# connect via an exported session string
client = Client.from_string_session("2065995342:eyJhbGciOiJIUzI1NiIsInR5cCI6...")
```

---

## 3. Client lifecycle & runners

There are two main ways to run the client and your bot:

### Option 1: Automatic management with `async with` (scripts and one-off calls)
Entering the `async with` block connects and authenticates; at the end of the block, websocket connections and other resources are cleaned up automatically:

```python
async with Client("my_bot") as client:
    await client.send_message("pv_ilia", "Hi, this is an automated script!")
```

### Option 2: Long-running bot with `client.run()` (for live bots)
For bots that need to listen for events and updates continuously, 24/7:

```python
from xyz_bale_core import Client, events

client = Client("bot_session")

@client.on(events.NewMessage)
async def on_message(event):
    if event.message.text == "سلام":
        await event.reply("Hello!")

# runs forever, until you press Ctrl+C in the terminal
client.run()
```
