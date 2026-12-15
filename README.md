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
