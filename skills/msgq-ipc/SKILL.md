---
name: msgq-ipc
description: برای پیاده‌سازی ارتباط پیام‌رسانی pub/sub بین فرایندهای یک ماشین با MSGQ، به‌ویژه بسته‌ی Python با نام msgq-ipc، از این مهارت استفاده کن. شامل ساخت publisher و subscriber، ارسال و دریافت bytes، timeout، Poller و همگام‌سازی readerها است.
---

# پیام‌رسانی محلی با MSGQ

MSGQ یک صف پیام سریع برای ارتباط بین برنامه‌های روی یک ماشین است. هر endpoint یک publisher و چند subscriber دارد. پیام‌ها به‌صورت bytes فرستاده می‌شوند؛ برای داده‌های ساخت‌یافته، آن‌ها را در برنامه‌ی فرستنده serialize و در گیرنده deserialize کن.

## نصب Python

```sh
python -m pip install msgq-ipc
```

## شروع سریع

```python
import msgq

publisher = msgq.pub_sock("hello")
subscriber = msgq.sub_sock("hello")

publisher.send(b"Hello from MSGQ!")
print(subscriber.receive())  # b'Hello from MSGQ!'
```

برای اجرای نمونه‌های publisher و subscriber در فرایندهای جداگانه، از ترمینال‌های جداگانه استفاده کن:

```sh
python -m msgq.examples.publisher --endpoint demo
python -m msgq.examples.subscriber --endpoint demo
```

## دریافت با timeout یا بدون انتظار

واحد `timeout` در ساخت subscriber و متد `setTimeout` میلی‌ثانیه است. با timeout یا دریافت non-blocking، `receive()` ممکن است `None` برگرداند:

```python
sub = msgq.sub_sock("demo", timeout=1000)
message = sub.receive()

sub.setTimeout(-1)  # بازگشت به انتظار نامحدود
message = sub.receive(non_blocking=True)  # bytes یا None
```

برای تخلیه‌ی پیام‌های در دسترس، از `msgq.drain_sock_raw(sub)` استفاده کن؛ اگر پیامی موجود نباشد، نتیجه `[]` است. با `wait_for_one=True`، ابتدا منتظر نخستین پیام می‌ماند و سپس باقی پیام‌های موجود را تخلیه می‌کند.

## پایش چند subscriber

`Poller` را برای پایش چند socket به‌کار ببر. هر socket را فقط یک بار ثبت کن و پس از آماده‌شدن، از همان socket پیام را دریافت کن:

```python
poller = msgq.Poller()
sub = msgq.sub_sock("demo", poller=poller)

ready_sockets = poller.poll(1000)  # میلی‌ثانیه؛ -1 یعنی انتظار نامحدود
for socket in ready_sockets:
    message = socket.receive()
```

می‌توان socket موجود را نیز با `poller.registerSocket(sub)` ثبت کرد. `poller.poll(0)` بی‌درنگ برمی‌گردد و در صورت آماده‌نبودن socketها، `[]` می‌دهد.

## همگام‌سازی readerها و خطاها

- `publisher.all_readers_updated()` بررسی می‌کند readerهای ردیابی‌شده به موقعیت نوشتن رسیده‌اند یا نه.
- `publisher.wait_for_readers(timeout=1.0, interval=0.01)` بر حسب ثانیه منتظر این وضعیت می‌ماند و در پایان مهلت، `TimeoutError` می‌دهد.
- این بررسی موقعیت صف را می‌سنجد، نه پردازش پیام در برنامه. حداقل یک reader ردیابی‌شده لازم است؛ readerهایی که با overwrite نامعتبر شده‌اند نادیده گرفته می‌شوند.
- خطای عمومی پیام‌رسانی `msgq.IpcError` است و تعارض publisher با `msgq.MultiplePublishersError` گزارش می‌شود.

## رفتار صف و محدودیت‌ها

- subscriber کند ممکن است هنگام چرخش ring buffer پیام از دست بدهد؛ این صف برای نگه‌داری نامحدود پیام‌ها نیست.
- فراخوانی‌های API شبکه‌ای یا بین‌ماشینی نیستند؛ publisher و subscriber باید روی یک ماشین کار کنند.
- برای استفاده از API در C یا C++، امضاها و الگوهای Python را حدس نزن. مستندات و نمونه‌های همان پروژه را بررسی کن:
  [مخزن MSGQ و مثال‌ها](https://github.com/commaai/msgq/tree/master/msgq/examples).
- مرجع پروژه و دستورهای build، lint و test در [README مخزن MSGQ](https://github.com/commaai/msgq/blob/master/README.md) آمده‌اند.
