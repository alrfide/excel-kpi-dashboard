<!-- cover-section:start -->
<p align="center"><img src="docs/cover.png" alt="لوحة مؤشرات من إكسل — Excel KPI Dashboard" width="100%"></p>

## لوحة مؤشرات من إكسل — Excel KPI Dashboard

يحوّل ملف Excel أو CSV إلى لوحة مؤشرات عربية RTL في ملف HTML واحد.

**▶ نموذج حي يعمل:** https://alrfide.github.io/excel-kpi-dashboard/ — الصق بياناتك وشاهد الإجمالي والتجميع حسب الفرع والاتجاه الشهري فوراً.

### المشكلة
أرقام مهمة مدفونة في ملف إكسل لا يقرأها أحد.

### الحل
إجمالي ومتوسط وأعلى وأدنى، تجميع حسب أي عمود، اتجاه شهري، رسوم أعمدة داخلية بلا مكتبات رسم.

### أمثلة ومميزات
- مبيعات حسب الفرع، اتجاه شهري، ملف واحد يُرسل ويُفتح في أي مكان.

**التقنيات:** Python، HTML واحد، رسوم داخلية.

> Turns an Excel/CSV file into an Arabic RTL KPI dashboard in a single HTML file: totals, averages, grouping by any column, monthly trend, built-in bar charts.

---
<!-- cover-section:end -->

# لوحة مؤشرات من Excel — Excel KPI Dashboard

حوّل ملف Excel أو CSV إلى لوحة مؤشرات عربية RTL في ملف HTML واحد:
إجمالي ومتوسط وأعلى وأدنى، تجميع حسب أي عمود، واتجاه شهري،
برسوم أعمدة داخلية بلا أي مكتبات رسم.

## التشغيل

```bash
python3 src/kpi.py samples/sales.csv --value amount --group category --date date -o report.html
python3 src/kpi.py sales.xlsx --value المبلغ --group الفرع --date التاريخ --title "مبيعات 2026"
python3 -m unittest discover tests -v
```

CSV يعمل بمكتبة Python القياسية؛ ملفات `.xlsx` تحتاج `openpyxl`.

## المزايا

- حسابات Decimal دقيقة، وتجاهل آمن للقيم غير الرقمية مع عدّها في التقرير
- حماية HTML escaping لكل النصوص القادمة من الملف
- تقرير واحد قابل للمشاركة أو الطباعة، يعمل دون إنترنت

## الحدود

ورقة واحدة وعمود قيمة واحد في كل تشغيل؛ لوحات متعددة الأوراق والمؤشرات
المخصصة توسعات عند الطلب.

---

Turn an Excel/CSV file into an Arabic RTL KPI dashboard as a single HTML
file: total/average/max/min cards, group-by bars and a monthly trend,
exact Decimal math, safe handling of non-numeric cells.

MIT © Abdulaleem Al-Rofaid

---

## اطلب نظاماً مشابهاً لنشاطك

أبني مواقع وأنظمة عربية RTL للمطاعم والمتاجر والعيادات والمعاهد: صفحة طلب واتساب، منيو QR، حجز مواعيد، لوحة تحكم، أو شات بوت دعم — بتصميم بهوية نشاطك وتسليم سريع.

- واتساب: https://wa.me/967771796368
- ملفي وخدماتي على Contra: https://contra.com/abdulaleem_alrfide_gvhbctkn
