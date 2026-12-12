# 🤖 Bot Development Guide (Events & Bot API)

**XyzBale** implements a modern, comprehensive event-driven system built on the two leading Python conventions (**Telethon** and **Pyrogram**). Use whichever style you prefer for real-time update handling.

---

## 1. Event class table

| Event Class | Trigger | Key Attributes | Active Methods |
| :--- | :--- | :--- | :--- |
| [`events.NewMessage`](#eventsnewmessage) | Any new message in a chat, group, or channel | `event.message`, `event.chat`, `event.sender` | `event.reply()`, `event.respond()` |
| [`events.MessageEdited`](#eventsmessageedited) | A message in a chat is edited | `event.message`, `event.chat`, `event.sender` | `event.reply()` |
| [`events.MessageDeleted`](#eventsmessagedeleted) | One or more messages deleted in a chat | `event.message_ids`, `event.chat_id` | — |
| [`events.CallbackQuery`](#eventscallbackquery) | A user taps an inline (glass) button | `event.data`, `event.from_user`, `event.message` | `event.answer()`, `event.edit()` |
| [`events.ChatAction`](#eventschataction) | A member joins, leaves, or is removed from a group | `event.user_joined`, `event.user_left`, `event.from_user` | `event.reply()` |
| [`events.UserTyping`](#eventsusertyping) | A user starts typing or recording a voice note | `event.chat_id`, `event.user_id`, `event.action` | — |

---

## 2. Event specs and filters

### `events.NewMessage`
The core event for bots and userbots. Pass arguments to this class to filter messages before they reach your handler:

#### Filter constructor parameters
| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `pattern` | `Union[str, Pattern]` | `None` | Regex pattern to match against the message text |
| `incoming` | `Optional[bool]` | `None` | If `True`, only process messages received from others |
| `outgoing` | `Optional[bool]` | `None` | If `True`, only process messages sent by us |
| `chats` | `Union[int, str, List]` | `None` | Restrict the event to one or more specific chats/groups |
| `forwards` | `Optional[bool]` | `None` | Filter forwarded messages |

#### `NewMessage` event object attributes
| Attribute | Type | Description |
| :--- | :--- | :--- |
| `event.message` | [`Message`](types.md#message) | The full received message object |
| `event.text` | `str` | Direct shortcut to the message text |
| `event.chat_id` | `Union[int, str]` | Id of the chat the message arrived in |
| `event.sender_id` | `Optional[int]` | Id of the user who sent the message |
| `event.pattern_match` | `re.Match` | The regex match object (groups via `group(1)`) |
| `event.is_private` | `bool` | Was the message sent in a private chat? |
| `event.is_group` | `bool` | Was the message sent in a group? |
| `event.is_channel` | `bool` | Was the message posted in a Bale channel? |

---

### `events.MessageEdited`
Fires when a message's text is edited in a chat.
Has the same attributes and methods as `events.NewMessage`.

---

### `events.MessageDeleted`
Fires as soon as one or more messages are deleted in a conversation.

| Attribute | Type | Description |
| :--- | :--- | :--- |
| `event.message_ids` | `List[int]` | Ids of the deleted messages |
| `event.chat_id` | `Union[int, str]` | Id of the chat the messages were deleted from |

---

### `events.CallbackQuery`
Fires when a user taps an inline button.

| Attribute | Type | Description |
| :--- | :--- | :--- |
| `event.data` | `str` | The string defined in the button's `callback_data` |
| `event.from_user` | [`User`](types.md#user) | The user who tapped the button |
| `event.message` | `Optional[Message]` | The message the button was attached to |

---

### `events.ChatAction`
Fires when members join, leave, or are removed from a group.

| Attribute | Type | Description |
| :--- | :--- | :--- |
| `event.user_joined` | `bool` | Did a new member join the group? |
| `event.user_left` | `bool` | Did a member leave or get removed? |
| `event.from_user` | `User` | The user who performed the action |

---

### `events.UserTyping`
Fires on typing / voice-recording status in a chat.

| Attribute | Type | Description |
| :--- | :--- | :--- |
| `event.chat_id` | `Union[int, str]` | Chat id |
| `event.user_id` | `int` | Id of the user who is typing |

### Useful event methods
| Method | Parameters | Description |
| :--- | :--- | :--- |
| `await event.reply(text, ...)` | `text: str, reply_markup=None` | Reply directly to the received message |
| `await event.respond(text, ...)` | `text: str, reply_markup=None` | Send a message in the same chat without replying |
| `await event.delete()` | — | Delete the sent message right away |

#### Telethon-style example
```python
from xyz_bale_core import Client, events

client = Client.from_firefox()

# 1. Extract regex groups (add two numbers)
@client.on(events.NewMessage(pattern=r"^/calc\s+(\d+)\s*\+\s*(\d+)$"))
async def calc_handler(event):
    n1 = int(event.pattern_match.group(1))
    n2 = int(event.pattern_match.group(2))
    await event.reply(f"Result: {n1 + n2} ✅")

# 2. Anti-link / word filter in groups
@client.on(events.NewMessage(incoming=True))
async def antilink_handler(event):
    if not event.is_group:
        return
    if "ble.ir/join/" in event.text or "t.me/" in event.text:
        await event.delete()
        await event.respond(f"Posting links is not allowed, user {event.sender_id}! ❌")

# 3. Dedicated /start handler
@client.on(events.NewMessage(pattern=r"^/start$"))
async def start_handler(event):
    await event.reply("Hi! Welcome to the XyzBale bot 🌟")

client.run()
```

---

## 3. Pyrogram style (`@client.on_message` + filters)

If you prefer separate decorators and bitwise combinators (`&`, `|`, `~`):

### Built-in filters table
| Filter | Functionality | Example |
| :--- | :--- | :--- |
| `filters.text` | Messages containing text | `filters.text` |
| `filters.command(name)` | Bot commands (starting with `/`) | `filters.command("start")` |
| `filters.regex(pattern)` | Regex match | `filters.regex(r"^price \w+")` |
| `filters.private` | One-on-one private chats | `filters.private` |
| `filters.group` | Groups and supergroups | `filters.group` |
| `filters.channel` | Channels | `filters.channel` |
| `filters.incoming` | Messages received from others | `filters.incoming` |
| `filters.outgoing` or `filters.me` | Messages sent by us | `filters.me` |
| `filters.reply` | Messages that are replies | `filters.reply` |
| `filters.photo` | Messages containing a photo | `filters.photo` |
| `filters.document` | Messages containing a document/file | `filters.document` |

#### Pyrogram-style example
```python
from xyz_bale_core import Client, filters
from xyz_bale_core.types import Message

client = Client("pyrogram_bot")

# Combine filters with AND and NOT:
# the /help command in private chats, only for incoming (not our own) messages
@client.on_message(filters.command("help") & filters.private & ~filters.me)
async def help_handler(c: Client, msg: Message):
    guide = (
        "Command guide:\n"
        "• /start - restart\n"
        "• /status - server status\n"
        "• /ping - check latency"
    )
    await msg.reply(guide)

client.run()
```
