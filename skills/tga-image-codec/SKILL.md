---
name: tga-image-codec
description: از @lunapaint/tga-codec برای خواندن فایل‌های TGA و تبدیل داده‌های پیکسلی RGBA به فایل TGA در پروژه‌های JavaScript و TypeScript استفاده کن.
---

# کار با فایل‌های TGA در JavaScript

برای خواندن و نوشتن فایل‌های TGA در Node.js از بسته‌ی `@lunapaint/tga-codec` به‌همراه `fs/promises` استفاده کن.

## نصب

```sh
npm install @lunapaint/tga-codec
```

## خواندن فایل TGA

```js
import { decodeTga } from '@lunapaint/tga-codec';
import * as fs from 'node:fs/promises';

async function decode(filepath) {
  const data = await fs.readFile(filepath);
  const decoded = await decodeTga(data);

  // داده‌ی پیکسل‌ها به‌شکل [r, g, b, a, ...] است.
  return decoded.image.data;
}
```

## نوشتن فایل TGA

`data` را با داده‌های پیکسلی RGBA و ابعاد تصویر به `encodeTga` بده. خروجی کدگذاری‌شده را در فایل بنویس:

```js
import { encodeTga } from '@lunapaint/tga-codec';
import * as fs from 'node:fs/promises';

async function encode(data, width, height, filepath) {
  const encoded = await encodeTga({ data, width, height });
  await fs.writeFile(filepath, encoded.data);
}
```

## نکته‌ها

- توابع نمونه `async` هستند؛ خطاهای خواندن، رمزگشایی، کدگذاری یا نوشتن فایل را مدیریت یا به فراخواننده منتقل کن.
- داده‌ی تصویر را کامل در کنسول چاپ نکن؛ برای بررسی، ابعاد یا تعداد بایت‌ها را ثبت کن.
- هنگام کدگذاری، آرایه‌ی پیکسل باید با ابعاد تصویر سازگار باشد و ترتیب کانال‌ها را مطابق RGBA نگه دار.
