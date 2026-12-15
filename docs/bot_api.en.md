# 🤖 The Official Bot API Engine (`BotApiClient`)

As of v0.6.0, `xyzbale` has a second engine alongside the superapp engine (`Client`,
forked from balenova): `BotApiClient`, vendored from the open-source project
[`Balethon`](https://github.com/Balethon/Balethon) (MIT license), built for making
**official Bale bots** (with a token from BotFather).

The two engines are fully independent — their protobuf schemas were checked to
have no symbol collisions — so you can safely use both in the same project.

!!! warning "Why isn't there one smart `Client` that auto-detects?"
    Both engines accept an overlapping `"<digits>:<rest>"`-shaped credential — a
    bot token can look a lot like a superapp session string. To avoid a silent
    wrong guess, the two engines are kept deliberately separate: `Client` is
    always the superapp engine, `BotApiClient` is always the official Bot API
    engine.

---

## Install and quick start

```bash
pip install xyzbale
```

```python
from xyzbale import BotApiClient
from xyzbale.bot_conditions import command

bot = BotApiClient("123456789:TOKEN_FROM_BOTFATHER")

@bot.on_message(command("start"))
async def start_handler(message):
    await message.reply("Hi! This bot runs on xyzbale ⚡")

bot.run()
```

`BotApiClient` isn't bot-token-only — exactly like Balethon itself, if you pass a
phone number instead of a token (`BotApiClient("+98912...")`), it switches into
its own lighter userbot mode (this is separate from the superapp engine's
`Client`, and doesn't have the wallet/banking/FSM/advanced-keyboard features).

---

## Method categories

`BotApiClient`'s methods are organized exactly as in Balethon, under these
categories:

| Category | Covers |
| :--- | :--- |
| `messages` | send/edit/delete messages, media, forwarding |
| `chats` | group/channel management, member lists, invites |
| `users` | fetching user info, blocking |
| `payments` | in-bot payments and invoices |
| `stickers` | sending and managing stickers |
| `invite_links` | creating and managing invite links |
| `bot_commands` | registering bot commands (`/start`, ...) |
| `updates` | polling and webhooks for receiving updates |
| `attachments` | uploading/downloading files and media |
| `auth` | bot login |

For filtering messages, ready-made conditions (`xyzbale.bot_conditions`) like
`command(...)`, `text`, `photo`, `author(...)`, `chat(...)` are available and
combine with `&`/`|`/`~` — exactly as in Balethon.

---

## Compared to the superapp engine

If you need to control a **real user account** (not a bot) — wallet, banking,
voice/video calls, or the full 690+ method protocol surface — use `Client` (the
superapp engine), not `BotApiClient`. See [Introduction & Architecture](index.en.md)
and the [full RPC reference](rpc-reference.en.md) for details.

---

## Origin and license

This engine is vendored verbatim from [`Balethon`](https://github.com/Balethon/Balethon)
(by Sajjad Alipour and contributors, MIT license) — only the imports were renamed
to `xyzbale_botapi`; the internal logic is untouched. The full copyright notice
is kept in `NOTICE.md` at the project root.
