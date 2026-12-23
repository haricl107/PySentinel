from datetime import datetime
from html import escape
from config import BASE_DIR

def write_status(results, every=60):
    stamp = datetime.now().isoformat(sep=' ', timespec='seconds')
    rows = []
    for r in results:
        status = r['status']
        color = {'OK':'#86efac','WARN':'#fde047','FAIL':'#fca5a5'}[status]
        rows.append(f'<tr><td>{escape(r["name"])}</td><td style="color:{color}">{status}</td><td>{escape(r["detail"])}</td><td>{stamp}</td></tr>')
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="{int(every)}"><title>PySentinel Status</title>
<style>body{{background:#0f172a;color:#e2e8f0;font:16px system-ui;padding:32px}}table{{width:100%;border-collapse:collapse;background:#1e293b}}td,th{{padding:14px;text-align:left;border-bottom:1px solid #475569;overflow-wrap:anywhere}}h1{{color:#7dd3fc}}.wrap{{overflow:auto}}</style></head>
<body><h1>PySentinel | System &amp; Website Status</h1><p>Last checked: {stamp} | Refresh: {every}s</p>
<div class="wrap"><table><thead><tr><th>Check</th><th>Status</th><th>Details</th><th>Last checked</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></body></html>"""
    path = BASE_DIR / 'status.html'
    temp = path.with_suffix('.tmp')
    temp.write_text(html, encoding='utf-8')
    temp.replace(path)
    return path
