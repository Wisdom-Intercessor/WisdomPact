# F-01 — Current RC Literary Examples: Exact Extraction and Digital-Witness Check — v0.1

**Date:** 2026-12-10  
**Parent records:**
- `F-01-Dual-Preservation-of-Literary-Examples-fa-en-v0.1.md`
- `F-01-Source-Edition-and-Translation-Selection-Register-fa-en-v0.1.md`

**Scope:** Exact extraction of Set B from the current Persian and English RC Markdown files, followed by a limited comparison against accessible digital text witnesses.  
**Status:** RC text extraction complete; digital-witness wording corroborated; critical-edition and translation selection remain open.  
**Boundary:** Audit record only. No operative Charter text, bibliography, quotation, or release setting is modified.

## 1. Source files and immutable identifiers

The current files were fetched from the repository's `main` branch on 2026-12-10.

| Language | Repository path | Blob SHA | Extracted lines |
|---|---|---|---:|
| Persian | `charter/CHARTER.md` | `169c5efcf444670ad7290a75a7514411a941fa5b` | 266–271 |
| English | `charter/CHARTER-EN.md` | `e485e811a69c743d9128779851c73ae547dd1343` | 295–298 |

These blob SHAs identify the exact source snapshots checked in this audit. Re-fetch and compare SHAs before any future edit.

## 2. Set B — exact Persian RC transcription

### RC-LIT-RUMI-01

**Location:** `charter/CHARTER.md`, line 270 (line wrapping continues at 271).

Raw RC text, transcribed without correction:

> مولوی (مثنوی، دفتر اول): «علم و حکمت زاید از لقمهٔ حالل / عشق و رقت آید از لقمهٔ حالل.»

**Observed raw-text issue:** The Persian source file spells the repeated word as `حالل` in both halves. The expected lexical spelling is `حلال`. This is recorded as a source-file anomaly, not silently corrected in this audit. It requires a separate, reviewed editorial change if confirmed against the authoritative manuscript/source file.

### RC-LIT-HAFEZ-01

**Location:** `charter/CHARTER.md`, line 267.

> حافظ، غزل ۳ در نسخهٔ دیجیتال گنجور (شماره‌گذاری وابسته به نسخه/ویرایش): «حدیث از مطرب و می‌گو و راز دهر کمتر جو / که کس نگشود و نگشاید به حکمت این معما را.»

The RC itself identifies Ganjoor ghazal 3 and already qualifies numbering as edition-dependent.

## 3. Set B — exact English RC transcription

### RC-LIT-RUMI-01

**Location:** `charter/CHARTER-EN.md`, line 297.

> Rumi (Masnavi, Book One): “Knowledge and wisdom are born of the lawful morsel; / love and tenderness come from the lawful morsel.”

The English file does not identify a translator, translation edition, publisher, year, or verse locator for this rendering. Do not describe it as a verified published translation.

### RC-LIT-HAFEZ-01

**Location:** `charter/CHARTER-EN.md`, line 296.

> Hafez, Ghazal 3 in the consulted Ganjoor digital edition (numbering may vary by edition): “Speak of the minstrel and the wine; seek less the secrets of the age, / for no one has unlocked, nor will unlock, this riddle by wisdom.”

The English file explicitly states that translator and edition attribution remain unverified and that the rendering is not represented as a verified published translation. Retain that qualification.

## 4. Digital-witness comparison

### Rumi — Masnavi, Book One

- Ganjoor's `Masnavi / daftar1 / sh88` page contains the same Persian couplet:
  - «علم و حکمت زاید از لقمهٔ حلال»
  - «عشق و رقّت آید از لقمهٔ حلال»
- The Masnavi.net text witness places the couplet at verse number 1644 in its Book I numbering and supplies an English rendering.
- The RC's attribution to *Masnavi*, Book One is therefore supported by the consulted digital witnesses at the level of work/book and wording.
- The RC's raw `حالل` spelling differs from the normalized text witness's `حلال`.
- The number 1644 is witness/edition-specific and must not be treated as universal without identifying the numbering system and selected Persian edition.

**Witnesses consulted:**
- Ganjoor: https://ganjoor.net/moulavi/masnavi/daftar1/sh88
- Masnavi.net, Book I, verse 1644: https://www.masnavi.net/1/50/eng/1/1644/
- Additional Masnavi.net context: https://www.masnavi.net/1/25/eng/1/1642/

### Hafez — Divan, Ghazal 3

- Ganjoor's ghazal 3 page contains the exact Persian couplet quoted in the RC.
- The cited couplet is verse 8 of the nine-verse ghazal in that digital witness.
- The page's metadata identifies its initial source as Wikidraj; it is a useful digital transcription/discovery witness, not by itself a critical scholarly edition.
- The RC's Persian quotation is textually consistent with the displayed Ganjoor witness, subject to orthographic/diacritic normalization.
- No English translator or published English edition for the RC rendering has been identified.

**Witnesses consulted:**
- Ganjoor: https://ganjoor.net/hafez/ghazal/sh3
- Alternate display of the same Ganjoor ghazal: https://ganjoor.net/hafez/ghazal/sh3/

## 5. Provisional disposition — Set B only

| Local ID | Textual wording against digital witness | Work / locator | Critical edition | English translation | Disposition |
|---|---|---|---|---|---|
| RC-LIT-RUMI-01 | Corroborated, with raw RC spelling anomaly `حالل` | *Masnavi*, Book I; Ganjoor section 88; Masnavi.net witness no. 1644 | Not selected / not checked | Translator and edition not identified | DIGITAL_WITNESS_CORROBORATED; NOT PRESERVED |
| RC-LIT-HAFEZ-01 | Corroborated against Ganjoor ghazal 3 | *Divan*, ghazal 3, verse 8 in consulted witness | Not selected / not checked | Translator and edition not identified | DIGITAL_WITNESS_CORROBORATED; NOT PRESERVED |

**Important:** “Digital-witness corroborated” is a limited textual finding. It does not establish a critical-edition reading, universal verse numbering, publication-grade translation, or approval for the operative Charter. No quotation is promoted to `PRESERVED`.

## 6. Required next controls

1. Obtain or identify the authoritative source file used to produce the current RC and determine whether `حالل` is a source typo or a rendering/transcription artifact.
2. Select named scholarly Persian editions for Rumi and Hafez; record editor, publisher, year, volume, page, and edition-specific verse/ghazal locator.
3. Compare Set A and Set B independently against those editions; preserve both sets under their existing local IDs.
4. Select a named English translation for each passage, or explicitly classify the current English wording as an in-house project translation with translator/production provenance.
5. Conduct a line-by-line Persian/English comparison, including punctuation, verse boundaries, orthography, and rendering integrity.
6. Submit any correction to the operative Charter only in a separate PR after the source decision is documented and approved.

**Release gate:** WisdomPact RC remains **HOLD**. This audit does not authorize publication, deployment, release, or modification of the operative Charter.

---

## 7. فارسی — استخراج دقیق نمونه‌های ادبی نسخه جاری RC و مقابله با شواهد دیجیتال

**دامنه:** استخراج عین نمونه‌های مجموعه ب از فایل‌های جاری فارسی و انگلیسی و مقابله محدود آن‌ها با شاهدهای متنی دیجیتال.  
**وضعیت:** استخراج متن انجام شد؛ متن با شاهدهای دیجیتال مقابله شد؛ انتخاب تصحیح علمی و ترجمه همچنان باز است.  
**مرز سند:** صرفاً سند ممیزی است و هیچ متن عملیاتی منشور، کتاب‌نامه، نقل‌قول یا وضعیت انتشار را تغییر نمی‌دهد.

### ۷ـ۱. فایل‌های مبنا و شناسه‌های ثابت

| زبان | مسیر مخزن | Blob SHA | خطوط استخراج‌شده |
|---|---|---|---:|
| فارسی | `charter/CHARTER.md` | `169c5efcf444670ad7290a75a7514411a941fa5b` | ۲۶۶ تا ۲۷۱ |
| انگلیسی | `charter/CHARTER-EN.md` | `e485e811a69c743d9128779851c73ae547dd1343` | ۲۹۵ تا ۲۹۸ |

این شناسه‌ها نسخه دقیق فایل‌های بررسی‌شده در شاخه `main` در تاریخ ۲۰۲۶-۱۲-۱۰ را مشخص می‌کنند. پیش از هر ویرایش آینده باید SHAها دوباره دریافت و تطبیق داده شوند.

### ۷ـ۲. استخراج دقیق مجموعه ب — نسخه فارسی RC

**نمونه RC-LIT-RUMI-01**  
**محل:** `charter/CHARTER.md`، خط ۲۷۰ و ادامه در خط ۲۷۱.

متن خام فایل، بدون اصلاح:

> مولوی (مثنوی، دفتر اول): «علم و حکمت زاید از لقمهٔ حالل / عشق و رقت آید از لقمهٔ حالل.»

**ناهنجاری مشاهده‌شده:** واژه در هر دو مصراع در فایل فارسی به صورت `حالل` ثبت شده است؛ املای درست واژه `حلال` است. این مورد در این سند صرفاً به‌عنوان ناهنجاری فایل ثبت می‌شود و بی‌صدا اصلاح نشده است. در صورت تأیید با منبع مبنا، اصلاح آن باید در تغییر ویراستاری مستقل و بازبینی‌شده انجام شود.

**نمونه RC-LIT-HAFEZ-01**  
**محل:** `charter/CHARTER.md`، خط ۲۶۷.

> حافظ، غزل ۳ در نسخهٔ دیجیتال گنجور (شماره‌گذاری وابسته به نسخه/ویرایش): «حدیث از مطرب و می‌گو و راز دهر کمتر جو / که کس نگشود و نگشاید به حکمت این معما را.»

خود نسخه RC غزل ۳ گنجور را معرفی کرده و وابستگی شماره‌گذاری به نسخه/ویرایش را نیز قید کرده است.

### ۷ـ۳. استخراج دقیق مجموعه ب — نسخه انگلیسی RC

**نمونه RC-LIT-RUMI-01**  
**محل:** `charter/CHARTER-EN.md`، خط ۲۹۷.

> Rumi (Masnavi, Book One): “Knowledge and wisdom are born of the lawful morsel; / love and tenderness come from the lawful morsel.”

فایل انگلیسی نام مترجم، چاپ ترجمه، ناشر، سال یا نشانی شماره بیت را مشخص نمی‌کند. این عبارت نباید ترجمه منتشرشده و تأییدشده معرفی شود.

**نمونه RC-LIT-HAFEZ-01**  
**محل:** `charter/CHARTER-EN.md`، خط ۲۹۶.

> Hafez, Ghazal 3 in the consulted Ganjoor digital edition (numbering may vary by edition): “Speak of the minstrel and the wine; seek less the secrets of the age, / for no one has unlocked, nor will unlock, this riddle by wisdom.”

نسخه انگلیسی صریحاً اعلام می‌کند که مترجم و چاپ ترجمه احراز نشده‌اند و این عبارت ترجمه منتشرشده و تأییدشده معرفی نمی‌شود. این قید باید حفظ شود.

### ۷ـ۴. مقابله با شاهدهای دیجیتال

**مولوی — مثنوی، دفتر اول**

- صفحه دفتر اول، بخش ۸۸ گنجور، همین بیت را با صورت «علم و حکمت زاید از لقمهٔ حلال / عشق و رقّت آید از لقمهٔ حلال» ثبت کرده است.
- شاهد متنی Masnavi.net این بیت را در شماره‌گذاری دفتر اول خود، بیت ۱۶۴۴ معرفی می‌کند و ترجمه انگلیسی نیز ارائه می‌دهد.
- بنابراین انتساب نسخه RC به مثنوی، دفتر اول، از نظر اثر/دفتر و متن با شاهدهای دیجیتال بررسی‌شده پشتیبانی می‌شود.
- املای خام `حالل` در فایل RC با صورت متنی شاهد دیجیتال یعنی `حلال` تفاوت دارد.
- شماره ۱۶۴۴ وابسته به نظام شماره‌گذاری شاهد/چاپ است و بدون تعیین تصحیح فارسی منتخب نباید شماره‌ای جهان‌شمول تلقی شود.

**شاهدها:**
- گنجور: https://ganjoor.net/moulavi/masnavi/daftar1/sh88
- Masnavi.net، دفتر اول، بیت ۱۶۴۴: https://www.masnavi.net/1/50/eng/1/1644/
- بافت متنی تکمیلی: https://www.masnavi.net/1/25/eng/1/1642/

**حافظ — دیوان، غزل ۳**

- صفحه غزل ۳ گنجور، بیت فارسی مورد استناد RC را عیناً در متن خود دارد.
- این بیت در شاهد دیجیتال بررسی‌شده، بیت هشتم از غزل نه‌بیتی است.
- فراداده صفحه، منبع اولیه متن را ویکی‌درج معرفی می‌کند؛ بنابراین این صفحه شاهد مفیدی برای کشف و مقابله متن است، اما به‌تنهایی تصحیح علمی و انتقادی محسوب نمی‌شود.
- متن فارسی RC با شاهد گنجور از نظر عبارت سازگار است؛ با این قید که رسم‌الخط و نشانه‌گذاری ممکن است نرمال‌سازی شده باشد.
- مترجم یا چاپ انگلیسی برای ترجمه فعلی RC شناسایی نشده است.

**شاهدها:**
- گنجور: https://ganjoor.net/hafez/ghazal/sh3
- نمایش جایگزین همان غزل: https://ganjoor.net/hafez/ghazal/sh3/

### ۷ـ۵. تعیین وضعیت موقت — فقط مجموعه ب

| شناسه | وضعیت متن در برابر شاهد دیجیتال | اثر و نشانی | تصحیح علمی | ترجمه انگلیسی | تعیین وضعیت |
|---|---|---|---|---|---|
| RC-LIT-RUMI-01 | متن تأیید متقابل شده؛ با ناهنجاری املایی خام `حالل` در RC | مثنوی، دفتر اول؛ بخش ۸۸ گنجور؛ شماره ۱۶۴۴ در شاهد Masnavi.net | انتخاب/بررسی نشده | مترجم و چاپ مشخص نیست | تأیید در حد شاهد دیجیتال؛ نه PRESERVED |
| RC-LIT-HAFEZ-01 | متن با غزل ۳ گنجور تأیید متقابل شده | دیوان، غزل ۳، بیت ۸ در شاهد بررسی‌شده | انتخاب/بررسی نشده | مترجم و چاپ مشخص نیست | تأیید در حد شاهد دیجیتال؛ نه PRESERVED |

**تذکر:** «تأیید در حد شاهد دیجیتال» فقط یک یافته محدود متنی است و به‌معنای تأیید تصحیح انتقادی، شماره‌گذاری جهان‌شمول ابیات، ترجمه انتشارپذیر یا تصویب متن عملیاتی منشور نیست. هیچ نقل‌قولی به وضعیت `PRESERVED` ارتقا نمی‌یابد.

### ۷ـ۶. کنترل‌های بعدی

۱. فایل منبع اصلی تولید نسخه RC شناسایی شود تا معلوم گردد `حالل` خطای منبع است یا حاصل استخراج/نمایش.  
۲. تصحیح‌های علمی فارسی نام‌دار برای مولوی و حافظ انتخاب و مصحح، ناشر، سال، جلد، صفحه و نشانی وابسته به همان چاپ ثبت شود.  
۳. مجموعه الف و ب جداگانه با تصحیح‌های منتخب مقابله شوند و شناسه‌های مستقل آن‌ها حفظ شود.  
۴. برای هر عبارت، ترجمه انگلیسی نام‌دار انتخاب شود؛ یا متن فعلی صریحاً «ترجمه پروژه» با منشأ تولید و مترجم مشخص طبقه‌بندی گردد.  
۵. مقابله خط‌به‌خط فارسی/انگلیسی شامل نشانه‌گذاری، مرزبندی ابیات، رسم‌الخط و سلامت نمایش انجام شود.  
۶. هر اصلاح در متن عملیاتی منشور فقط پس از ثبت تصمیم منبع و تأیید لازم، در PR جداگانه ارائه شود.

**دروازه انتشار:** وضعیت WisdomPact RC همچنان **HOLD** است. این ممیزی مجوز انتشار، استقرار، عرضه یا تغییر متن عملیاتی منشور محسوب نمی‌شود.
