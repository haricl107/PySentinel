import csv
from collections import defaultdict
from datetime import datetime
from config import BASE_DIR

UPTIME = BASE_DIR / 'uptime.csv'
FIELDS = ['time', 'url', 'status_code', 'response_ms', 'status']

def log_website(result):
    header = not UPTIME.exists() or UPTIME.stat().st_size == 0
    with UPTIME.open('a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if header:
            writer.writeheader()
        writer.writerow(dict(time=datetime.now().isoformat(timespec='seconds'),
                             url=result['url'], status_code=result['status_code'],
                             response_ms=result['response_ms'], status=result['status']))

def report():
    if not UPTIME.exists():
        print('No website results yet. Run python main.py first.')
        return
    groups = defaultdict(list)
    with UPTIME.open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            groups[row['url']].append(row)
    print('===== WEBSITE UPTIME REPORT =====')
    for url, rows in groups.items():
        available = [r for r in rows if r['status'] in ('OK', 'WARN')]
        times = [float(r['response_ms']) for r in rows if r['response_ms']]
        average = f'{sum(times)/len(times):.2f} ms' if times else 'N/A'
        print(f'{url}: {100*len(available)/len(rows):.2f}% uptime | Avg response: {average} | Checks: {len(rows)}')

if __name__ == '__main__':
    report()
