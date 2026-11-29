# دروازه‌های کیفیت | Quality Gates

| Gate | بررسی | نتیجهٔ مجاز |
|---|---|---|
| G0 Discovery | منبع و نوع اثر شناخته شده | DISCOVERED |
| G1 Rights | حق دریافت/بازنشر و انتساب روشن | RIGHTS_APPROVED یا LINK_ONLY |
| G2 Provenance | edition، نسخه، URL و زمان دریافت ثبت | SOURCE_CHECKED |
| G3 Structural | شناسه‌ها، شمار، قالب و پوشش | STRUCTURALLY_VALIDATED |
| G4 Integrity | checksum و diff upstream | INTEGRITY_VERIFIED |
| G5 Scholarly | مقابلهٔ متن/ترجمه/تفسیر توسط بازبین | CONTENT_REVIEWED |
| G6 Release | همهٔ gateهای لازم پاس شده | APPROVED_FOR_RELEASE |

## عدم‌تطابق
هر شکست باید به‌عنوان issue ثبت شود و شامل شناسهٔ edition، فایل، خطا، شواهد، شدت، مسئول و وضعیت اصلاح باشد. هیچ gate با هشدار یا حدس دور زده نمی‌شود.

## حدود آزمون خودکار
اسکریپت‌ها می‌توانند ساختار، شمار، مسیر فایل، metadata و checksum را کنترل کنند. آن‌ها به‌تنهایی صحت متن قرآن، صحت ترجمه، اعتبار تفسیر، مجوز حقوقی یا اجماع علمی را اثبات نمی‌کنند.
