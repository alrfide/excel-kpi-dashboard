"""Excel/CSV -> Arabic RTL KPI dashboard (single HTML file, inline SVG charts).

Usage: python3 src/kpi.py sales.xlsx --value amount --group category --date date -o report.html
CSV works with the stdlib alone; .xlsx needs openpyxl.
"""
import argparse
import csv
import html
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation


def read_rows(path):
    if path.lower().endswith(".xlsx"):
        from openpyxl import load_workbook
        ws = load_workbook(path, read_only=True, data_only=True).active
        rows = list(ws.iter_rows(values_only=True))
        header = [str(h).strip() for h in rows[0]]
        return [dict(zip(header, r)) for r in rows[1:] if any(v is not None for v in r)]
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def to_decimal(v):
    try:
        return Decimal(str(v).replace(",", "").strip())
    except (InvalidOperation, AttributeError):
        return None


def analyse(rows, value_col, group_col=None, date_col=None):
    values, groups, months, skipped = [], defaultdict(Decimal), defaultdict(Decimal), 0
    for r in rows:
        v = to_decimal(r.get(value_col))
        if v is None:
            skipped += 1
            continue
        values.append(v)
        if group_col:
            groups[str(r.get(group_col) or "—")] += v
        if date_col and r.get(date_col):
            raw = r[date_col]
            try:
                d = raw if isinstance(raw, datetime) else datetime.fromisoformat(str(raw)[:10])
                months[d.strftime("%Y-%m")] += v
            except ValueError:
                pass
    total = sum(values, Decimal(0))
    return {
        "count": len(values), "skipped": skipped, "total": total,
        "average": (total / len(values)) if values else Decimal(0),
        "max": max(values) if values else Decimal(0),
        "min": min(values) if values else Decimal(0),
        "groups": sorted(groups.items(), key=lambda kv: kv[1], reverse=True),
        "months": sorted(months.items()),
    }


def _bars(pairs, color="#0ea5e9"):
    if not pairs:
        return "<p>لا بيانات</p>"
    top = max(v for _, v in pairs) or Decimal(1)
    out = []
    for label, v in pairs:
        pct = float(v / top * 100)
        out.append(f'<div class="row"><span>{html.escape(str(label))}</span>'
                   f'<div class="bar" style="width:{pct:.1f}%;background:{color}"></div>'
                   f'<b>{v:,.2f}</b></div>')
    return "\n".join(out)


def render(stats, title="لوحة المؤشرات"):
    cards = [("الإجمالي", stats["total"]), ("عدد السجلات", stats["count"]),
             ("المتوسط", stats["average"]), ("الأعلى", stats["max"]), ("الأدنى", stats["min"])]
    card_html = "".join(
        f'<div class="card"><small>{k}</small><strong>{v:,.2f}</strong></div>'
        if isinstance(v, Decimal) else
        f'<div class="card"><small>{k}</small><strong>{v}</strong></div>' for k, v in cards)
    return f"""<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>body{{font-family:system-ui;background:#0f172a;color:#e2e8f0;margin:0;padding:24px}}
.wrap{{max-width:900px;margin:auto}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}}
.card{{background:#1e293b;border-radius:14px;padding:16px}}.card strong{{display:block;font-size:24px;color:#38bdf8}}
section{{background:#1e293b;border-radius:14px;padding:16px;margin-top:16px}}
.row{{display:flex;align-items:center;gap:10px;margin:8px 0}}.row span{{width:140px}}
.bar{{height:18px;border-radius:6px;min-width:2px}}</style>
<div class="wrap"><h1>{html.escape(title)}</h1><div class="cards">{card_html}</div>
<section><h2>حسب المجموعة</h2>{_bars(stats['groups'])}</section>
<section><h2>حسب الشهر</h2>{_bars(stats['months'], '#22c55e')}</section>
<p>سجلات تم تجاهلها لقيم غير رقمية: {stats['skipped']}</p></div></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--value", required=True)
    ap.add_argument("--group")
    ap.add_argument("--date")
    ap.add_argument("--title", default="لوحة المؤشرات")
    ap.add_argument("-o", "--out", default="report.html")
    a = ap.parse_args()
    stats = analyse(read_rows(a.file), a.value, a.group, a.date)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(render(stats, a.title))
    print(f"{a.out}: total={stats['total']} count={stats['count']}")


if __name__ == "__main__":
    main()
