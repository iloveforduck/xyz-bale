# 🤖 موتور Bot API رسمی (`BotApiClient`)

از نسخه‌ی ۰.۶.۰، `xyzbale` علاوه بر موتور سوپراپ (`Client`، فورک balenova)، یک موتور دوم هم داره: `BotApiClient`، که از پروژه‌ی متن‌باز [`Balethon`](https://github.com/Balethon/Balethon) (مجوز MIT) وندور شده و برای ساخت **بات رسمی بله** (با توکن از BotFather) طراحی شده.

این دو موتور کاملاً مستقل‌ان — پروتکل‌های protobuf جدایی دارن که بررسی شده هیچ تداخلی باهم ندارن، پس می‌تونی هم‌زمان از هر دو تو یه پروژه استفاده کنی.

!!! warning "چرا یک `Client` واحد که خودش تشخیص بده نیست؟"
    هر دو موتور از یه شکل مشابه رشته (`digits:rest`) برای ورودی استفاده می‌کنن — یه توکن بات شبیه یه سشن سوپراپ به‌نظر می‌رسه. برای جلوگیری از تشخیص اشتباه و خاموش، این دو موتور عمداً جدا نگه داشته شدن: `Client` همیشه موتور سوپراپه، `BotApiClient` همیشه موتور Bot API رسمی.

---

## نصب و شروع سریع

```bash
pip install xyzbale
```

```python
from xyzbale import BotApiClient
from xyzbale.bot_conditions import command

bot = BotApiClient("123456789:TOKEN_FROM_BOTFATHER")

@bot.on_message(command("start"))
async def start_handler(message):
    await message.reply("سلام! بات روی xyzbale بالا اومد ⚡")

bot.run()
```

`BotApiClient` همون‌طور که اسمش می‌گه فقط با توکن بات کار نمی‌کنه — دقیقاً مثل خود Balethon، اگه به‌جای توکن یه شماره تلفن بدی (`BotApiClient("+98912...")`)، وارد حالت userbot سبک‌تر خودش می‌شه (این غیر از موتور سوپراپ `Client` هست و امکانات wallet/banking/FSM/کیبورد پیشرفته رو نداره).

---

## دسته‌بندی متدها

متدهای `BotApiClient` به همون شکلی که در Balethon سازمان‌دهی شده، در دسته‌های زیر در دسترسن:

| دسته | توضیح |
|---|---|
| `messages` | ارسال/ویرایش/حذف پیام، رسانه، فوروارد |
| `chats` | مدیریت گروه/کانال، لیست اعضا، دعوت |
| `users` | دریافت اطلاعات کاربر، مسدودسازی |
| `payments` | پرداخت و فاکتور درون‌بات |
| `stickers` | ارسال و مدیریت استیکر |
| `invite_links` | ساخت و مدیریت لینک دعوت |
| `bot_commands` | ثبت دستورات بات (`/start`, ...) |
| `updates` | polling و وبهوک برای دریافت آپدیت |
| `attachments` | آپلود/دانلود فایل و رسانه |
| `auth` | ورود بات به سیستم |

برای فیلتر کردن پیام‌ها، شرط‌های آماده (`xyzbale.bot_conditions`) مثل `command(...)`, `text`, `photo`, `author(...)`, `chat(...)` و ترکیب‌شون با `&`/`|`/`~` در دسترسه — دقیقاً مثل خود Balethon.

---

## مقایسه با موتور سوپراپ

اگه نیاز به کنترل یک **اکانت واقعی کاربر** (نه بات) داری — کیف‌پول، بانکداری، تماس صوتی/تصویری، یا دسترسی کامل به ۶۹۰+ متد پروتکل بله — از `Client` (موتور سوپراپ) استفاده کن، نه `BotApiClient`؛ جزئیاتش رو در [معرفی و معماری](index.md) و [مرجع کامل RPCها](rpc-reference.md) ببین.

---

## منشأ و لایسنس

این موتور عیناً از سورس [`Balethon`](https://github.com/Balethon/Balethon) (توسط Sajjad Alipour و همکاران، مجوز MIT) وندور شده، فقط importها به `xyzbale_botapi` تغییر نام یافتن — منطق داخلیش دست‌نخورده‌ست. نوتیس کپی‌رایت کامل در فایل `NOTICE.md` در ریشه‌ی پروژه موجوده.
