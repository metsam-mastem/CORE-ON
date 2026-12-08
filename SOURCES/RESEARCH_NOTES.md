# یادداشت کاوش منابع و مشابهات | Research Notes

تاریخ بررسی: 2026-11-30. این فهرست discovery است، نه تأیید حقوق بازنشر.

## منابع و پروژه‌های مهم

### fawazahmed0/quran-api
README مخزن ادعا می‌کند بیش از 90 زبان و بیش از 440 ترجمه دارد؛ فهرست editionها و ملفات باید از خود مخزن استخراج و هر edition جداگانه بررسی شود. برخی ترجمه‌ها OCR شده‌اند و ممکن است خطا داشته باشند. مجوز نرم‌افزار مخزن، مجوز خود ترجمه‌ها را اثبات نمی‌کند.

### TarteelAI/quranic-universal-library (QUL)
نمونهٔ قوی برای معماری مدیریت محتوا: ترجمه و تفسیر، صوت و قطعه‌بندی صوت، اسکریپت عربی، چیدمان مصحف، مدیریت کاربران، نسخه‌بندی محتوا، import/export، صرف و نحو قرآنی. بهترین الگو برای مدل CMS و workflow بازبینی است.

### spa5k/tafsir_api
کاتالوگ API آن تعداد زیادی تفسیر و زبان را عرضه می‌کند و مدل static JSON/CDN برای مصرف‌کننده ساده است. باید پوشش واقعی هر اثر، آیات خالی، نسخه و مجوز اثر جداگانه بررسی شود.

### mjmirza/quran-dataset
نمونهٔ ارزشمند برای کیفیت داده: ساختار 114 سوره و 6236 آیه، دادهٔ واژه‌به‌واژه، hash در سطح آیه/سوره/corpus و گزارش اعتبارسنجی چندلایه. وضعیت مجوز فایل‌های فعلی و منشأ هر داده باید قبل از استفاده دوباره بررسی شود.

### dotquran/corpus
نمونهٔ خروجی چندرسم‌الخطی در JSON/YAML/XML و تفکیک نسخه‌های Uthmani و Simple؛ برای ingest چنداسکریپتی مفید است.

### nafiskabbo/quran-dataset
الگوی schema و pipeline برای متن، ترجمه، transliteration، صوت، metadata، export و CI validation.

### Quranpedia API و Quran Gallery
برای کاوش بیشتر متن، ترجمه، تفسیر، موضوعات، metadata کلمه/صفحه و صوت مناسب‌اند؛ شرایط API، نرخ درخواست، انتساب و بازنشر باید از منبع اصلی ثبت شود.

## قابلیت‌های متمایز پیشنهادی CORE-ON
1. Edition-aware multilingual reader: نمایش ترجمه‌ها با نام مترجم، نسخه، تاریخ و تفاوت‌ها.
2. Ayah provenance ledger: هر آیه و هر ترجمه قابل ردیابی تا منبع و checksum.
3. Cross-edition diff: آشکارسازی اختلاف متن، شماره‌گذاری، basmala و پاورقی.
4. Tafsir comparison matrix: مقایسهٔ اقوال با انتساب دقیق و بدون ادغام مصنوعی.
5. Knowledge forest: چندین درخت موضوعی که یک مفهوم را از مسیرهای مختلف به آیات متصل می‌کنند.
6. Unknowns engine: فهرست خلأها، اختلاف‌ها، منابع متعارض و پرسش‌های بی‌پاسخ.
7. Word-level navigation: اتصال آیه به token، ریشه، lemma، صرف، نحو و صوت؛ هر dataset با مجوز مستقل.
8. Mushaf image viewer: پیوند آیه/کلمه به صفحه و مختصات تصویر، در صورت مجاز بودن تصویر و metadata.
9. Reproducible corpus build: دریافت، validate، hash، diff و تولید نسخه با pipeline تکرارپذیر.
10. Scholarly review workflow: وضعیت draft / source-checked / reviewed / approved / disputed.

## منابع وب
- https://github.com/fawazahmed0/quran-api
- https://github.com/TarteelAI/quranic-universal-library
- https://github.com/spa5k/tafsir_api
- https://github.com/mjmirza/quran-dataset
- https://github.com/dotquran/corpus
- https://github.com/nafiskabbo/quran-dataset
- https://github.com/mohamed-soubhi/quran-graph

تذکر: این یادداشت‌ها راهنمای کشف‌اند. پیش از کپی یا توزیع هر فایل، شرایط دقیق همان asset و نسخه بررسی شود.