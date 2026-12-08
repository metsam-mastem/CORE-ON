# قراردادهای داده | Data Contracts

## رکورد آیه
فیلدهای الزامی: id، surah، ayah، text_edition_id، text، script، qiraah، riwayah، source_id، checksum، validation_status. شناسهٔ پایدار به صورت quran:16:97 است. متن باید دقیقاً همان متن دریافتی از edition باشد.

## رکورد نسخه
فیلدهای الزامی: id، title، language، resource_type، author_or_translator، source_id، source_version، license، attribution، retrieved_at، coverage، completeness_status، checksum، validation_report.

## مقالهٔ دانشنامه
فیلدهای الزامی: id، title_ar/fa/en، abstract_ar/fa/en، claims، quran_references، bibliography، terminology، uncertainty_notes، reviewer_status، revision_history.

## منشأ
هر artifact تولیدشده باید input IDs، نسخهٔ ابزار/اسکریپت، پارامترها، زمان، checksum خروجی و lineage را ثبت کند.

## اصل مهم
هیچ داده‌ای را با حدس پر نکنید. دادهٔ ناقص باید با وضعیت INCOMPLETE و محدودهٔ فقدان ثبت شود.