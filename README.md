# ⚡ XyzBale (ایکس‌وای‌زد بله)

> **فریم‌ورک فوق‌سریع، ناهمگام (Async) و مدرن پایتون برای پیام‌رسان و سوپراپ بله**  
> *Next-Generation High-Performance Async Python Framework for Bale Messenger & SuperApp*

[![PyPI version](https://img.shields.io/badge/pypi-v0.5.0-0088cc.svg?logo=pypi&logoColor=white)](https://pypi.org/project/xyzbale/)
[![Documentation](https://img.shields.io/badge/docs-GitHub%20Pages-0088cc.svg)](https://YOURUSER.github.io/xyzbale/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Syntax](https://img.shields.io/badge/syntax-Telethon%20%26%20Pyrogram-blueviolet.svg)](https://github.com/YOURUSER/xyzbale)
[![Zero RPC](https://img.shields.io/badge/API-Zero--RPC%20Pure%20Python-success.svg)](https://github.com/YOURUSER/xyzbale)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

📚 **وب‌سایت مستندات آنلاین و راهنمای کامل:**  
👉 **[https://YOURUSER.github.io/xyzbale/](https://YOURUSER.github.io/xyzbale/)**

---

## 🌟 چرا XyzBale؟

* 🚫 **خداحافظی با RPC و خطاهای خام سرور (Zero-RPC):** دیگر نیازی به سر و کله زدن با Protobuf، ساختارهای درهم‌تنیده پیام، یا متدهای ناشناخته نیست. همه چیز در قالب متدهای سرراست و قابل فهم پایتون در دسترس است.
* 🦊 **شناسایی خودکار سشن فایرفاکس (`Client.from_firefox()`):** اتصال آنی به حساب فعال شما در مرورگر Firefox (لینوکس، ویندوز و مک) بدون نیاز به دریافت کد پیامکی مجدد.
* ⚡ **پشتیبانی دوگانه از سینتکس Telethon و Pyrogram:**
  * سبک تلتون: `@app.on(events.NewMessage(pattern=r"^/start", incoming=True))`
  * سبک پایروگرام: `@app.on_message(filters.command("start") & filters.private)`
* 💬 **دسترسی سریع و شهودی (Dot-Access):** دسترسی مستقیم به مقادیر پیام بدون باز کردن دیکشنری: `msg.text`, `msg.chat.title`, `msg.from_user.username`, `msg.id`, `msg.is_outgoing`.
* 🎯 **متدهای کنشی روی خود شیء پیام (Active Record):** پاسخ مستقیم با `await msg.reply("...")`، ویرایش پیام با `await msg.edit("...")`، حذف با `await msg.delete()` و ری‌اکشن با `await msg.react("🔥")`.
* 🗂️ **دریافت هوشمند گفتگوها (`await app.get_dialogs()`):** بازگرداندن اشیاء سطح بالای `Dialog` شامل آخرین پیام، تعداد پیام‌های خوانده‌نشده، عنوان کانال یا گروه بدون دغدغه تبدیل Peer.
* 🔍 **پرینت ساختاریافته و زیبا (`print(msg)`):** نمایش شفاف و فرمت‌شده‌ی اشیاء در لاگ‌ها و کنسول دیباگ.
* 💳 **پشتیبانی جامع از امکانات سوپراپ بله:** کیف‌پول، پاکت هدیه، کارت به کارت، کیبوردهای شیشه‌ای و اینلاین، نظرسنجی و تماس‌های صوتی-تصویری WebRTC/LiveKit.

---

## 📦 نصب

```bash
pip install xyzbale
```

یا نصب آخرین نسخه مستقیم از سورس مخزن:
```bash
pip install git+https://github.com/YOURUSER/xyzbale.git
```

---

## 🚀 شروع سریع (Quickstart)

### ۱. اتصال خودکار از طریق سشن فایرفاکس (بدون کد پیامکی)

```python
import asyncio
from xyzbale import Client

async def main():
    # اتصال مستقیم به سشن فعال در فایرفاکس شما
    app = Client.from_firefox()

    async with app:
        me = await app.get_me()
        print(f"Logged in as: {me.full_name} (@{me.username})")

        # ارسال پیام به چت شخصی (Saved Messages)
        msg = await app.send_message(f"{me.id}|1", "سلام از ایکس‌وای‌زد بله 🚀")
        print(f"پیام ارسال شد با شناسه: {msg.id}")

        # ویرایش پیام
        await asyncio.sleep(1)
        await msg.edit("پیام ویرایش گردید ✅")

if __name__ == "__main__":
    asyncio.run(main())
```

---

### ۲. ساخت ربات پاسخ‌گو به سبک تلتون (Telethon-Style Events)

```python
from xyzbale import Client, events

app = Client("my_bot")

# دریافت دستور /start با پترن ریجکس و فقط پیام‌های ورودی
@app.on(events.NewMessage(pattern=r"^/start", incoming=True))
async def start_handler(event: events.NewMessage):
    # خروجی پرینت بسیار مرتب و خوانا
    print(event)

    # پاسخ مستقیم و ارسال ری‌اکشن
    await event.reply(f"درود {event.from_user.first_name}! ربات ایکس‌وای‌زد بله آماده است ⚡")
    await event.react("❤️")

# دریافت دستور پینگ
@app.on(events.NewMessage(pattern=r"^پینگ$", incoming=True))
async def ping_handler(event: events.NewMessage):
    await event.reply("پونگ! 🏓")

# اجرای دائمی کلاینت
app.run()
```

---

### ۳. دریافت لیست گفتگوها و پیام‌های اخیر (Dialogs)

```python
import asyncio
from xyzbale import Client

async def main():
    async with Client.from_firefox() as app:
        # دریافت ۵ گفتگوی اخیر به صورت آبجکت‌های ساخت‌یافته
        dialogs = await app.get_dialogs(limit=5)
        
        for d in dialogs:
            title = d.chat.title or d.chat.full_name or d.chat.id
            last = d.top_message.text if d.top_message else "(بدون متن)"
            print(f"[{d.chat.type.value}] {title} | خوانده‌نشده: {d.unread_count} | آخرین پیام: {last[:30]}")

asyncio.run(main())
```

---

### ۴. ارسال کیبورد شیشه‌ای و اینلاین (Inline Keyboards)

```python
import asyncio
from xyzbale import Client
from xyzbale.keyboards import InlineKeyboardButton, InlineKeyboardMarkup

async def main():
    async with Client.from_firefox() as app:
        # ساخت کیبورد شیشه‌ای
        keyboard = InlineKeyboardMarkup().add(
            InlineKeyboardButton("🌐 وب‌سایت مستندات", url="https://YOURUSER.github.io/xyzbale/"),
            InlineKeyboardButton("⚡ پشتیبانی", callback_data="support_click"),
        )

        target_chat = f"{app.user_id}|1"
        await app.send_message(target_chat, "یکی از گزینه‌های زیر را انتخاب نمایید:", reply_markup=keyboard)

asyncio.run(main())
```

---

### ۵. ورود با شماره تلفن و کد تایید ترمینالی

```python
import asyncio
from xyzbale import Client

async def login_flow():
    # ساخت کلاینت با نام نشست دلخواه (ذخیره امن در sessions/my_account.session)
    app = Client("my_account")
    await app.start()
    
    me = await app.get_me()
    print(f"ورود موفق به حساب: {me.full_name}")
    await app.close()

asyncio.run(login_flow())
```

---

## 📂 ساختار ماژولار و مهندسی پروژه (Clean Architecture)

```
new library for bale/
├── src/
│   └── xyzbale_core/ (و xyzbale/)
│       ├── types/                  # تایپ‌های سطح بالا همراه با متدهای متصل (Active Record)
│       │   ├── user.py             # User با متدهای .send_message()، .block()، .unblock()
│       │   ├── chat.py             # Chat با متدهای .send_message()، .send_photo()، .leave()
│       │   ├── message.py          # Message با دسترسی دات‌اکسس (.text, .from_user, .buttons)
│       │   ├── dialog.py           # Dialog و DialogsList
│       │   ├── media.py            # Photo, Video, Audio, Voice, Document
│       │   ├── keyboard.py         # InlineKeyboardMarkup و ReplyKeyboardMarkup
│       │   └── events.py           # ChatActionEvent, CallbackQueryEvent, UserTypingEvent
│       ├── enums.py                # تمامی ثابت‌ها و تایپ‌های عددی (ChatType, ChatAction, ...)
│       ├── events.py               # رویدادهای Telethon-Style (@app.on(events.NewMessage))
│       ├── filters.py              # فیلترهای منطقی ترکیبی (& و | و ~) و ریجکس
│       ├── client.py               # کلاینت قدرتمند آسنکرون با بیش از ۸۳۰ متد
│       ├── session.py              # ذخیره‌سازی امن سشن و اتصال مستقیم به Firefox
│       └── transports/             # لایه ارتباطی پایدار WebSocket و gRPC-web
├── tests/                          # بیش از ۱۳۰ تست خودکار برای تضمین پایداری
└── docs/                           # مستندات کامل و کاتالوگ متدها
```

---

## 🔀 دو موتور در یک پکیج (v0.6.0)

از نسخه‌ی ۰.۶.۰، `xyzbale` دو موتور کاملاً مستقل رو، بعد از تست هم‌زیستی امن (بدون تداخل protobuf)، در یک پکیج کنار هم جمع کرده:

| | `xyzbale.Client` (بدون تغییر) | `xyzbale.BotApiClient` (جدید) |
|---|---|---|
| **منشأ** | fork از [`balenova`](https://github.com/iliasync/balenova) | وندور شده از [`Balethon`](https://github.com/Balethon/Balethon) |
| **نوع اتصال** | سشن واقعی کاربر (Firefox/Chromium/شماره تلفن) | توکن بات رسمی (BotFather) **یا** شماره تلفن (userbot سبک‌تر خود Balethon) |
| **قابلیت‌ها** | ۶۹۰+ متد RPC، کیف‌پول، بانکداری، پاکت هدیه، تماس صوتی/تصویری LiveKit، FSM، کیبورد، سینتکس دوگانه Telethon/Pyrogram | پرداخت، استیکر، لینک دعوت، دستورات بات، وبهوک/polling — API رسمی بله |
| **مثال ساخت** | `Client.from_firefox()` یا `Client("+98912...")` | `BotApiClient("TOKEN")` یا `BotApiClient("+98912...")` |

```python
# موتور سوپراپ (بدون تغییر نسبت به قبل)
from xyzbale import Client, events
app = Client.from_firefox()

# موتور Bot API رسمی (جدید)
from xyzbale import BotApiClient
bot = BotApiClient("TOKEN_FROM_BOTFATHER")

@bot.on_message()
async def greet(message):
    await message.reply("Hello from the official Bot API!")

bot.run()
```

⚠️ **چرا یک `Client` هوشمند که خودش تشخیص بده نساختم:** هر دو موتور از یه شکل مشابه رشته (`digits:rest`) برای credential استفاده می‌کنن (توکن بات در مقابل `user_id:jwt` سشن سوپراپ) — تشخیص خودکار می‌تونست بی‌سروصدا موتور اشتباه رو برگردونه. به‌جاش صریح انتخاب کن: `Client` یا `BotApiClient`.

## 🛡️ لایسنس (License)

این پروژه تحت مجوز معتبر **MIT License** به صورت متن‌باز منتشر شده است.

> **منشأ پروژه:** `xyzbale` ترکیبی از دو پروژه‌ی متن‌باز MIT است: [`balenova`](https://github.com/iliasync/balenova) (موتور سوپراپ) و [`Balethon`](https://github.com/Balethon/Balethon) (موتور Bot API رسمی). هر دو نوتیس کپی‌رایت اصلی در فایل `NOTICE.md` حفظ شده‌اند، همان‌طور که MIT الزام می‌کند.
> **Project origin:** `xyzbale` combines two MIT-licensed open-source projects: [`balenova`](https://github.com/iliasync/balenova) (the superapp engine) and [`Balethon`](https://github.com/Balethon/Balethon) (the official Bot API engine). Both original copyright notices are preserved in `NOTICE.md`, as required by the MIT license.