[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# إضافة Chrome MV3 بلوحة جانبية لاستخراج الجداول وخزنة AES-GCM

</div>

[![CI](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

<div dir="rtl">

> **هيكل إضافة متصفح Manifest V3 للقراءة فقط: استخراج الجداول من الصفحة النشطة ومنع التكرار بـ 4 حقول، مع تشفير التوكن محلياً عبر WebCrypto AES-GCM وتصدير `.xlsx` و CSV.**

---

## عرض التنفيذ الحي ومعاينة النتائج

</div>

![Live Execution Demo](assets/demo.gif)

<div dir="rtl">

### قبل المعالجة ← بعد المعالجة (مخرجات معتمدة)

</div>

![Before and After Preview](assets/preview.png)

<div dir="rtl">

> **ملاحظة الخصوصية (NDA):** تم إخفاء جميع أسماء الشركات والنطاقات والمعرفات التجريبية بالرمز `**`، ولا يحتوي المستودع على أي مفاتيح API أو روابط خاصة.

---

## لمن هذا الحل وما المشكلات التي يعالجها؟

| الفئة المستهدفة | المشكلة اليدوية | النتيجة المؤتمتة |
| :--- | :--- | :--- |
| **فرق الأبحاث والمشتريات** | نوافذ Popup التقليدية تغلق تلقائياً بمجرد النقر خارجها أثناء التصفح | لوحة `sidePanel` ثابتة في المتصفح طوال الجلسة |
| **العملاء المهتمون بالأمان** | تخزين مفاتيح API كنص واضح يعرض البيانات للخطر | توليد مفتاح تشفير AES-256-GCM غير قابل للاستخراج عبر WebCrypto |
| **فرق عمليات البيانات** | تكرار الصفوف عبر الصفحات المتجاورة وتلف الأحرف في CSV | إزالة التكرار بـ 4 حقول وتصدير CSV بترميز `utf-8-sig` و `.xlsx` |

---

## المزايا ومخطط سير العمل

</div>

```mermaid
flowchart LR
    A["Active Public Tab DOM"] --> B["Content Script Selector + 4-Field Dedup"]
    B --> C["MV3 Side Panel Table Preview"]
    D["IndexedDB AES-GCM Key"] --> C
    C --> E["utf-8-sig CSV Download / Python .xlsx Formatter"]
```

<div dir="rtl">

- **متوافق تماماً مع Manifest V3:** تفعيل اللوحة الجانبية بشكل سليم مع أيقونات 16/48/128 حقيقية.
- **خزنة WebCrypto AES-GCM:** تشفير إعدادات المستخدم محلياً دون أي مفاتيح مضمنة.
- **فحص أمان CSP آلياً:** اختبارات تتأكد من خلو الكود من `eval()` و `innerHTML`.
- **محول Python مرافق:** تحويل لقطات JSON إلى جداول `.xlsx` منسقة.

---

## مقتطف من الكود الأساسي

</div>

```javascript
const key = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(obj)));
```

<div dir="rtl">

---

## التشغيل السريع والاختبارات الآلية

</div>

```bash
pip install -r requirements.txt
python export_to_excel.py --output-dir out
python -m unittest discover -s tests -v
```

<div dir="rtl">

---

## هل ترغب في معاينة مجانية على بياناتك؟

أرسل 1–2 عينة عبر [mrhusiling.github.io](https://mrhusiling.github.io#estimator) أو البريد `mr.husiling@gmail.com` للحصول على **معاينة مجانية من 20 صفاً** قبل الطلب.

</div>
