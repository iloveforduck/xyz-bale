# 📦 Types & Data Models

Every object sent or received in **XyzBale** is implemented as a strongly-typed Python `dataclass` following Telegram's standard structure. You get direct dot-access to every field, plus built-in active-record methods.

---

## Main object index
| Type | Description |
| :--- | :--- |
| [`Message`](#message) | A message, with text, sender, media, and active actions (`reply`, `edit`, `delete`, `download`) |
| [`User`](#user) | A user or bot account on Bale |
| [`Chat`](#chat) | A private chat (PV), group, or channel |
| [`Dialog`](#dialog) | A row in the chat list, with its unread count |
| [`CallbackQuery`](#callbackquery) | The object received when a user taps an inline button |
| [`ChatPermissions`](#chatpermissions) | Group member permissions and restrictions |
| [`Contact`](#contact) | A shared contact card and phone number |
| [`Location`](#location) | A geographic location (latitude/longitude) |
| [`Photo`](#photo) | An image sent in a chat |
| [`Document`](#document) | An uncompressed document/file |
| [`Audio`](#audio) | An audio/music file |
| [`Voice`](#voice) | A recorded voice message, with waveform |
| [`Video`](#video) | A video file, with dimensions and duration |
| [`Sticker`](#sticker) | A Bale sticker, with its emoji |
| [`InlineKeyboardMarkup`](#inlinekeyboardmarkup) | A grid of inline buttons attached to a message |
| [`ReplyKeyboardMarkup`](#replykeyboardmarkup) | A custom bottom-of-screen keyboard |

---

## `Message`
<span class="badge telethon">Active Record</span>

Represents a message on Bale. Every message received from an event, or returned by a send method, is this type.

### Fields
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `int` | Unique numeric message id in the chat |
| `chat` | [`Chat`](#chat) | The chat/group/channel this message belongs to |
| `from_user` | `Optional[`[`User`](#user)`]` | The sender (if sent by a user) |
| `text` | `str` | The message text or media caption |
| `date` | `int` | Send time as a Unix timestamp |
| `reply_to_message_id` | `Optional[int]` | Id of the message this one replies to |
| `forward_from` | `Optional[`[`User`](#user)`]` | Original sender if this message was forwarded |
| `media` | `Optional[Union[Photo, Document, Audio, Video, Voice, Sticker, Location, Contact]]` | Media attached to the message |
| `is_outgoing` | `bool` | Was this message sent by us? |
| `raw` | `dict` | The full, raw dictionary from the Bale server |

### Active methods
| Method | Parameters | Description |
| :--- | :--- | :--- |
| `reply(text, ...)` | `text: str, reply_markup=None` | Reply directly to this message |
| `edit(text)` | `text: str` | Edit this message's text in place |
| `delete()` | — | Delete this message from the chat |
| `pin()` | — | Pin this message in the group/chat |
| `react(emoji)` | `emoji: str` | Add a reaction emoji (e.g. "❤️", "👍") to this message |
| `download()` | — | Download the message's media as raw `bytes` |

##### Example
```python
@client.on(events.NewMessage)
async def message_handler(event):
    msg: Message = event.message

    # reply directly:
    reply = await msg.reply("Got your message! 🌸")

    # react:
    await msg.react("🔥")

    # download any attached file:
    if msg.media:
        data = await msg.download()
        print(f"Downloaded {len(data)} bytes.")
```

---

## `User`
Represents a user, contact, or bot account on Bale.

### Fields
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `int` | Unique numeric user id on Bale |
| `name` | `str` | The user's display name |
| `username` | `Optional[str]` | Public handle (without the `@`) |
| `phone` | `Optional[str]` | Phone number, if privacy settings allow it |
| `about` | `Optional[str]` | Status text / bio |
| `is_bot` | `bool` | Is this account a bot? |
| `is_self` | `bool` | Is this the currently logged-in account? |
| `raw` | `dict` | The full server dictionary |

### Properties / shortcuts
- `mention`: builds `@username` or a direct link to the user.
- `first_name`: extracts the first part of the display name.

---

## `Chat`
Represents a conversation context: a private chat, a group, or a broadcast channel.

### Fields
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `Union[int, str]` | Unique chat id on Bale |
| `title` | `str` | Group title, channel name, or contact's name in a private chat |
| `type` | `ChatType` | Chat type from `bale.enums.ChatType` (`PRIVATE`, `GROUP`, `CHANNEL`) |
| `username` | `Optional[str]` | Public username of the channel or public group |
| `about` | `Optional[str]` | Description/bio of the group or channel |
| `members_count` | `Optional[int]` | Member count |
| `raw` | `dict` | Raw server data |

### Properties
- `is_private`: `True` if this is a one-on-one private chat.
- `is_group`: `True` if this is a regular group or supergroup.
- `is_channel`: `True` if this is a Bale channel.

---

## `Dialog`
Represents a row in the chat-list screen.

### Fields
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `Union[int, str]` | The chat id this dialog refers to |
| `title` | `str` | Chat title/name |
| `unread_count` | `int` | Number of unread messages |
| `last_message` | `Optional[Message]` | The most recently exchanged message |
| `is_pinned` | `bool` | Whether the chat is pinned |
| `is_muted` | `bool` | Whether the chat is muted |

---

## `CallbackQuery`
The event object for an inline button tap.

### Fields and methods
| Field / Method | Type | Description |
| :--- | :--- | :--- |
| `data` | `str` | The payload from the button's `callback_data` |
| `from_user` | [`User`](#user) | The user who tapped the button |
| `message` | `Optional[Message]` | The message the button was attached to |
| `await answer(text, alert=False)` | — | Show a toast or alert popup to the user |
| `await edit(text, ...)` | — | Quickly edit the message the button sits under |

---

## `ChatPermissions`
Configures member permissions inside a group.

| Field | Type | Default | Description |
| :--- | :--- | :---: | :--- |
| `can_send_messages` | `bool` | `True` | Allow sending text messages |
| `can_send_media` | `bool` | `True` | Allow sending photos, videos, and files |
| `can_send_polls` | `bool` | `True` | Allow sending polls |
| `can_invite_users` | `bool` | `True` | Allow adding friends to the group |
| `can_pin_messages` | `bool` | `False` | Allow pinning messages |
| `can_change_info` | `bool` | `False` | Allow changing group name/bio |

---

## `Location` and `Contact`

### `Location`
| Field | Type | Description |
| :--- | :--- | :--- |
| `latitude` | `float` | Latitude |
| `longitude` | `float` | Longitude |

### `Contact`
| Field | Type | Description |
| :--- | :--- | :--- |
| `phone_number` | `str` | Contact's phone number |
| `name` | `str` | Contact's full name |
| `user_id` | `Optional[int]` | Bale user id, if registered |

---

## Media objects

### `Photo`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | File access id |
| `file_size` | `int` | File size in bytes |
| `width` | `int` | Width in pixels |
| `height` | `int` | Height in pixels |

### `Document`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | File id |
| `file_name` | `Optional[str]` | Original filename with extension |
| `file_size` | `int` | File size in bytes |
| `mime_type` | `Optional[str]` | Standard MIME type |

### `Voice`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | Voice message id |
| `duration` | `int` | Duration in seconds |
| `file_size` | `int` | Size in bytes |

### `Audio`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | Audio track id |
| `file_name` | `Optional[str]` | Music file name |
| `duration` | `int` | Playback length in seconds |
| `file_size` | `int` | Size in bytes |
| `mime_type` | `Optional[str]` | Audio format |

### `Video`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | Video file id |
| `width` | `int` | Width in pixels |
| `height` | `int` | Height in pixels |
| `duration` | `int` | Duration in seconds |
| `file_size` | `int` | Size in bytes |

### `Sticker`
| Field | Type | Description |
| :--- | :--- | :--- |
| `file_id` | `str` | Sticker id |
| `width` | `int` | Width |
| `height` | `int` | Height |
| `emoji` | `Optional[str]` | The sticker's associated emoji |

---

## `InlineKeyboardMarkup`
An inline keyboard placed under a message:
```python
from xyz_bale_core.types import InlineKeyboardMarkup, InlineKeyboardButton

markup = InlineKeyboardMarkup([
    [InlineKeyboardButton(text="Open website 🌐", url="https://ble.ir")],
    [InlineKeyboardButton(text="Account info 📊", callback_data="btn_info")]
])
```

---

## `ReplyKeyboardMarkup`
A custom keyboard that replaces the phone's own keyboard at the bottom of the screen:
```python
from xyz_bale_core.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍️ View products"), KeyboardButton(text="📦 Track order")],
        [KeyboardButton(text="📞 Share phone number", request_contact=True)]
    ],
    resize_keyboard=True
)
```
