# 🎛️ Keyboards & Buttons

The Bale messenger supports both standard keyboard types:
1. **Inline (glass) keyboard**: buttons placed directly under the message, used to open a link or send a callback event when tapped.
2. **Custom (reply) keyboard**: buttons shown at the bottom of the chat, replacing the phone's own keyboard, used to type text or share a phone number.

---

## 1. Inline keyboard (`InlineKeyboardMarkup`)

### Inline button fields (`InlineKeyboardButton`)
| Parameter | Type | Required | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `text` | `str` | <span class="badge required">Yes</span> | — | The text displayed on the button |
| `url` | `Optional[str]` | <span class="badge optional">No</span> | `None` | A link opened in the browser on tap |
| `callback_data` | `Optional[str]` | <span class="badge optional">No</span> | `None` | Text payload sent to the bot server on tap |

### Building a multi-row inline keyboard
```python
from xyz_bale_core.types import InlineKeyboardMarkup, InlineKeyboardButton

keyboard = InlineKeyboardMarkup([
    # row 1: two buttons side by side
    [
        InlineKeyboardButton("📦 Our products", callback_data="btn_products"),
        InlineKeyboardButton("🛍️ Cart", callback_data="btn_cart"),
    ],
    # row 2: one wide button
    [
        InlineKeyboardButton("🌐 Visit our site", url="https://github.com/YOURUSER/xyz-bale")
    ]
])

await client.send_message(
    chat_id="pv_ilia",
    text="Welcome to the Bale store! Pick an option:",
    reply_markup=keyboard
)
```

---

## 2. Handling inline tap events (`CallbackQuery`)

When a user taps an inline button carrying `callback_data`, an `events.CallbackQuery` event is received:

```python
from xyz_bale_core import Client, events

client = Client("bot_session")

@client.on(events.CallbackQuery)
async def handle_callbacks(event):
    data = event.data
    user_id = event.sender_id

    if data == "btn_products":
        await event.answer("Loading the product list...")
        await event.edit("Available products:\n1. Gold package\n2. Silver package")
    elif data == "btn_cart":
        await event.answer("Your cart is currently empty!", alert=True)

client.run()
```

---

## 3. Bottom reply keyboard (`ReplyKeyboardMarkup`)

### Reply keyboard fields
| Parameter | Type | Required | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `keyboard` | `List[List[KeyboardButton]]` | <span class="badge required">Yes</span> | — | A matrix of rows and buttons |
| `resize_keyboard` | `bool` | <span class="badge optional">No</span> | `True` | Fit the keyboard size to its content |
| `one_time_keyboard` | `bool` | <span class="badge optional">No</span> | `False` | Hide the keyboard after one use |

### Reply buttons (`KeyboardButton`)
| Parameter | Type | Required | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `text` | `str` | <span class="badge required">Yes</span> | — | Text sent when the button is tapped |
| `request_contact` | `bool` | <span class="badge optional">No</span> | `False` | Request the user's verified phone number |

### Example: a reply keyboard requesting a phone number
```python
from xyz_bale_core.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton("📱 Sign up with my phone number", request_contact=True)],
        [KeyboardButton("📄 Terms & conditions"), KeyboardButton("❓ Help")]
    ],
    resize_keyboard=True
)

await client.send_message(
    chat_id="pv_ilia",
    text="To access your account panel, share your number using the button below:",
    reply_markup=menu
)
```

### Removing the bottom keyboard (`ReplyKeyboardRemove`)
```python
from xyz_bale_core.types import ReplyKeyboardRemove

await client.send_message(
    chat_id="pv_ilia",
    text="The menu keyboard has been removed.",
    reply_markup=ReplyKeyboardRemove()
)
```
