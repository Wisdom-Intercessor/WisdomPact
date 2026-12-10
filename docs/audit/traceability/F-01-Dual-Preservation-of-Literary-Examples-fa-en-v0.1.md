# F-01 — Dual Preservation Decision for Literary Examples — v0.1

**Date:** 2026-12-10  
**Related register:** `docs/audit/traceability/F-01-Source-Edition-and-Translation-Selection-Register-fa-en-v0.1.md`  
**Status:** Owner/editor decision recorded; source/edition verification remains open.  
**Boundary:** Audit record only. No operative Charter wording, citations, or release status is changed.

## 1. Decision

Preserve **both literary-example sets**. They are distinct examples with separate documentary roles; neither replaces, silently corrects, or duplicates the other.

- **Set A — mother-source:** retain the Rumi and Hafez examples on mother-source page 40 as source-history examples.
- **Set B — current RC:** retain the different Rumi and Hafez examples in the current RC literary-definition section as additional editorial examples.

Present and cite the sets separately. Do not collapse them into one quotation or imply that they are the same passages.

## 2. Set A — mother-source examples

| Local ID | Passage | Current locator | Required control |
|---|---|---|---|
| H40-REF-LIT-01 | Rumi — «از جمادی مردم و نامی شدم...» | *Mathnawi*, Book III, verses 3901 ff. | Verify wording and lineation against a selected scholarly Persian edition; record editor, edition, volume/page/verse. Nicholson is only a candidate English translation pending verification. |
| H40-REF-LIT-02 | Hafez — «آدمی در عالم خاکی نمی‌آید به دست...» | *Divan*, ghazal 470 in the consulted digital witness | Compare with a critical edition and textual witnesses; record editor, edition, incipit, and edition-specific numbering. Digital numbering is not universal. |

## 3. Set B — current RC examples

| Local ID | Passage | Current locator | Required control |
|---|---|---|---|
| RC-LIT-RUMI-01 | Rumi — a different passage from the mother-source quotation | *Mathnawi*, Book I, as cited in current RC | Preserve independently. Extract exact incipit and verse/page locator from current Persian and English RC files; verify original and rendering independently. |
| RC-LIT-HAFEZ-01 | Hafez — a different passage from the mother-source quotation | Ghazal 3 in the Ganjoor witness cited by current RC | Preserve independently. Confirm incipit, compare a scholarly edition, and record translator/edition for any English rendering. The current rendering's unverified translator/edition status remains explicit. |

Exact wording and edition-level locators for Set B must be transcribed from the current RC files during the next verification pass; they are not reconstructed from memory here.

## 4. Bilingual and bibliographic controls

- Assign each example a stable local ID and separate source record.
- Record Persian original, transliteration (if used), English translation, translator, edition, year, and locator separately.
- Label an in-house English rendering **project translation**; do not imply it is a published translation.
- Distinguish direct quotation, translation, paraphrase, and commentary.
- Identify Set A as mother-source/source-history examples and Set B as additional RC editorial examples.
- Preserve edition-specific numbering; where numbering differs, include the incipit and explain the numbering system.
- Do not mark any quotation `PRESERVED` until exact text, attribution, edition, and locator are verified.
- Keep disputed readings or attributions qualified.

## 5. Work sequence and release gate

1. Retrieve current Persian and English RC files from their actual repository paths and record blob SHAs.
2. Transcribe Set B passages and bibliographic notes without changing them.
3. Select and verify scholarly Persian editions for both poets and all four passages.
4. Select English translations independently and record publication details and exact locators; otherwise label the rendering as a project translation.
5. Perform bilingual line-by-line comparison and inspect the previously flagged Persian extraction/rendering corruption.
6. Update the source-edition register with separate Set A and Set B records after verification.
7. Submit any proposed operative-text or bibliography edits in a separate PR.

**Release status:** WisdomPact RC remains **HOLD**. This decision does not approve an RC/release, promote any reference to `PRESERVED`, or authorize publication/deployment.

## 6. فارسی — تصمیم حفظ دو مجموعه نمونه ادبی

### تصمیم

هر دو مجموعه نمونه ادبی حفظ می‌شوند و هیچ‌یک جایگزین دیگری نیست:

- **مجموعه الف — نمونه‌های منبع مادر:** ارجاعات رومی و حافظ در صفحه ۴۰ منبع مادر، به‌عنوان نمونه‌های تاریخی و تبار متنی حفظ می‌شوند.
- **مجموعه ب — نمونه‌های نسخه جاری RC:** نمونه‌های متفاوت رومی و حافظ در بخش تعریف ادبی نسخه فعلی RC، به‌عنوان نمونه‌های تکمیلی و مستقل حفظ می‌شوند.

این دو مجموعه باید جداگانه معرفی و ارجاع‌دهی شوند؛ نباید آن‌ها را یک نقل‌قول یا یک مجموعه واحد جلوه داد.

### مجموعه الف — منبع مادر

| شناسه | عبارت | نشانی فعلی | کنترل لازم |
|---|---|---|---|
| H40-REF-LIT-01 | مولوی — «از جمادی مردم و نامی شدم...» | مثنوی، دفتر سوم، ابیات ۳۹۰۱ به بعد | مقابله متن و شماره ابیات با تصحیح علمی منتخب؛ ثبت مصحح، چاپ، جلد و صفحه/بیت. ترجمه نیکلسون فعلاً فقط نامزد بررسی است. |
| H40-REF-LIT-02 | حافظ — «آدمی در عالم خاکی نمی‌آید به دست...» | دیوان، غزل ۴۷۰ در شاهد دیجیتال بررسی‌شده | مقابله با تصحیح انتقادی و شواهد نسخه‌ای؛ ثبت مصحح، چاپ، مطلع و شماره‌گذاری همان چاپ. شماره‌گذاری دیجیتال جهان‌شمول نیست. |

### مجموعه ب — نسخه جاری RC

| شناسه | عبارت | نشانی فعلی | کنترل لازم |
|---|---|---|---|
| RC-LIT-RUMI-01 | مولوی — عبارتی متفاوت از نمونه منبع مادر | مثنوی، دفتر اول، مطابق ارجاع RC | مستقل حفظ شود. مطلع و نشانی دقیق ابیات مستقیماً از فایل‌های جاری فارسی و انگلیسی استخراج و جداگانه راستی‌آزمایی شود. |
| RC-LIT-HAFEZ-01 | حافظ — عبارتی متفاوت از نمونه منبع مادر | غزل ۳ در شاهد گنجور مورد استفاده RC | مستقل حفظ شود. مطلع و متن با تصحیح علمی مقابله شود و مترجم/چاپ هر ترجمه انگلیسی مشخص گردد. وضعیت نامشخص مترجم و چاپ ترجمه فعلی باید آشکار بماند. |

عبارت دقیق و نشانی نسخه‌شناختی مجموعه ب باید در مرحله بعد از فایل‌های جاری RC استخراج شود؛ در این سند از بازسازی آن بر پایه حافظه خودداری شده است.

### قواعد دوزبانه و کتاب‌شناختی

- برای هر نمونه شناسه پایدار و رکورد منبع مستقل تعریف شود.
- متن فارسی، آوانویسی، ترجمه انگلیسی، مترجم، چاپ، سال و نشانی دقیق جداگانه ثبت شوند.
- ترجمه تهیه‌شده در پروژه با عنوان «ترجمه پروژه» مشخص شود و ترجمه منتشرشده قلمداد نشود.
- نقل‌قول مستقیم، ترجمه، بازگویی و تفسیر از یکدیگر متمایز باشند.
- مجموعه الف به‌عنوان نمونه‌های منبع مادر و مجموعه ب به‌عنوان نمونه‌های تکمیلی ویراستاری RC معرفی شوند.
- شماره‌گذاری مختص هر چاپ حفظ شود؛ در صورت اختلاف، مطلع و روش شماره‌گذاری نیز ذکر شود.
- هیچ نمونه‌ای تا پیش از تأیید متن، انتساب، چاپ و نشانی دقیق به وضعیت `PRESERVED` ارتقا نیابد.
- قرائت‌ها یا انتساب‌های مورد اختلاف با قید و احتیاط ثبت شوند.

### ترتیب اجرا و دروازه انتشار

۱. بازیابی فایل‌های واقعی فارسی و انگلیسی RC و ثبت blob SHA.  
۲. استخراج عین نمونه‌های مجموعه ب و یادداشت‌های کتاب‌شناختی بدون تغییر.  
۳. انتخاب و مقابله تصحیح‌های علمی فارسی برای هر دو شاعر و هر چهار نمونه.  
۴. تعیین مستقل ترجمه‌های انگلیسی و ثبت مشخصات چاپ و نشانی؛ در غیر این صورت، درج برچسب «ترجمه پروژه».  
۵. مقابله خط‌به‌خط دوزبانه و بررسی خرابی استخراج/نمایش فارسی که پیش‌تر در بخش ادبی RC مشاهده شده است.  
۶. به‌روزرسانی رجیستر نسخه و ترجمه با رکوردهای مستقل مجموعه الف و ب پس از راستی‌آزمایی.  
۷. ارائه هر تغییر پیشنهادی در متن عملیاتی یا کتاب‌نامه در PR جداگانه.

**وضعیت انتشار:** WisdomPact RC همچنان **HOLD** است. این تصمیم به‌معنای تأیید انتشار RC، ارتقای هیچ ارجاعی به `PRESERVED` یا مجوز انتشار/استقرار نیست.
