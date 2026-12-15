# ⚡ XyzBale

<div class="hero-card">
  <div class="hero-title">XyzBale Documentation</div>
  <div class="hero-subtitle">
    A blazing-fast, modern, async (AsyncIO) Python framework for the Bale messenger and super-app<br>
    Full coverage of 830+ Pythonic methods with a dual Telethon / Pyrogram-style syntax
  </div>
  <div>
    <span class="badge badge-async">AsyncIO</span>
    <span class="badge badge-telethon">Telethon Syntax</span>
    <span class="badge badge-pyrogram">Pyrogram Style</span>
    <span class="badge badge-success">Zero-RPC</span>
    <span class="badge badge-warning">MIT Licensed</span>
  </div>
</div>

---

!!! info "Two engines, one package (since v0.6.0)"
    These docs focus on the **superapp engine** (`Client`) — the one with 690+
    protocol methods, wallet, banking, and voice/video calls. If you want to build
    an **official Bale bot** with a BotFather token instead, use `BotApiClient`;
    see [The Official Bot API Engine](bot_api.en.md).

## 🌟 Highlights

<div class="card-grid">
  <div class="feature-card">
    <div class="feature-icon">🚫</div>
    <h3>Pure Python experience (Zero-RPC)</h3>
    <p>No need to deal with raw Protobuf structures or bare web calls. Everything is exposed as clean, fully type-hinted Python methods.</p>
  </div>
  <div class="feature-card">
    <div class="feature-icon">🦊</div>
    <h3>Automatic browser login</h3>
    <p>One line, <code>Client.from_firefox()</code>, connects directly to your active Firefox web session — no SMS code required.</p>
  </div>
  <div class="feature-card">
    <div class="feature-icon">⚡</div>
    <h3>Familiar Telethon / Pyrogram syntax</h3>
    <p>Full support for event-driven decorators such as <code>@app.on(events.NewMessage)</code> and <code>@app.on_message</code>, plus combinable filters (<code>&</code>, <code>|</code>, <code>~</code>).</p>
  </div>
  <div class="feature-card">
    <div class="feature-icon">💬</div>
    <h3>Direct dot-access</h3>
    <p>Simple access to message attributes: <code>msg.text</code>, <code>msg.chat.title</code>, <code>msg.from_user.username</code>, <code>msg.is_outgoing</code>.</p>
  </div>
  <div class="feature-card">
    <div class="feature-icon">🎯</div>
    <h3>Action methods on the object itself</h3>
    <p>Reply instantly on the message object with no extra lookups: <code>await msg.reply("...")</code>, <code>await msg.edit("...")</code>, <code>await msg.delete()</code>.</p>
  </div>
  <div class="feature-card">
    <div class="feature-icon">💳</div>
    <h3>Full super-app feature set</h3>
    <p>Complete support for banking and card-to-card transfers, gift packets, inline keyboards, a finite-state machine (FSM), and live audio/video WebRTC calls.</p>
  </div>
</div>

---

## 🚀 Quick start, in seconds

=== "Telethon style"

    ```python
    from xyzbale import Client, events

    # Create the client (auto-connect from Firefox, or pass a session name)
    app = Client.from_firefox()

    # Receive incoming messages matching a regex pattern
    @app.on(events.NewMessage(pattern=r"^/start", incoming=True))
    async def on_start(event: events.NewMessage):
        print(f"New message from {event.from_user.first_name}: {event.text}")
        await event.reply("Hi! The XyzBale bot is up and running 🚀")
        await event.react("❤️")

    # Run forever, listening for updates
    app.run()
    ```

=== "Pyrogram style"

    ```python
    from xyzbale import Client, filters
    from xyzbale.types import Message

    app = Client.from_firefox()

    # Receive command messages in private chats
    @app.on_message(filters.command("start") & filters.private)
    async def on_start(client: Client, message: Message):
        await message.reply(f"Hello {message.from_user.first_name}! Ready to go ⚡")
        await message.react("👍")

    app.run()
    ```

---

## 📊 XyzBale vs. the old way

| Capability | XyzBale | Raw / legacy approach |
| :--- | :---: | :---: |
| **Code simplicity** | Very high (no protocol plumbing) | Complex, requires Protobuf knowledge |
| **Event system** | Structured Telethon-style classes (`events.*`) | Raw, untyped dictionaries |
| **Browser login** | ✅ One line (`Client.from_firefox()`) | ❌ Requires manual token extraction |
| **Attribute access** | ✅ Dot-access (`msg.text`, `msg.chat`) | ❌ Multi-level dictionaries |
| **Object action methods** | ✅ `msg.reply()`, `msg.edit()`, `msg.delete()` | ❌ Separate calls with long parameter lists |
| **Error handling** | Dedicated Pythonic exceptions | Opaque numeric server errors |

---

## 📚 Full documentation index (Telegram-style)

* [🚀 Installation & authentication guide](installation.md): SMS, Firefox, and JWT-token login methods.
* [🤖 Bot development guide (Event API)](bot_development.md): event classes and Telethon/Pyrogram filters reference.
* [💬 Method reference: messages & media](methods_messages.md): full parameter tables for sending, editing, deleting, forwarding, and pinning.
* [👥 Method reference: chats & groups](methods_chats.md): parameters for listing chats, managing groups, admins, and permissions.
* [👤 Method reference: users & profile](methods_users.md): parameters for fetching users, username search, blocking, and editing names.
* [📦 Data types & models](types.md): fields and active methods of the `Message`, `User`, `Chat`, `Dialog`, and `Media` objects.
* [🎛️ Keyboards and inline buttons](keyboards.md): building inline markup, handling callbacks, and reply buttons.
* [🍳 Cookbook & real-world projects](cookbook.md): ready-made support bots, anti-spam, downloaders, and FSM registration flows.
* [❓ FAQ](faq.md): answers to the most common technical and architectural questions.
