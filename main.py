import argparse
import json
import os
import time
from alerts import AlertTracker
from dashboard import write_status
from datetime import datetime
from config import BASE_DIR, load_config
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from uptime_report import log_website, report

HISTORY = BASE_DIR / 'history.json'
COLORS = {'OK': '\033[92m', 'WARN': '\033[93m', 'FAIL': '\033[91m'}

def load_history():
    if not HISTORY.exists():
        return []
    return json.loads(HISTORY.read_text(encoding='utf-8'))

def save_history(results):
    history = load_history()
    history.append({'timestamp': datetime.now().isoformat(timespec='seconds'), 'results': results})
    HISTORY.write_text(json.dumps(history[-50:], indent=2), encoding='utf-8')

def show_summary():
    history = load_history()
    counts = {}
    for entry in history:
        for result in entry['results']:
            name = result['name']
            counts[name] = counts.get(name, 0) + int(result['status'] == 'FAIL')
    print('===== FAILURE SUMMARY =====')
    print(f'Total saved runs: {len(history)}')
    for name, count in counts.items():
        print(f'{name}: {count} failures')

def run_monitor():
    c = load_config()
    checks = [DiskSpaceCheck(c['disk_path'], c['min_free_percent']),
              FolderSizeCheck(c['watch_folder'], c['max_folder_mb']),
              LargeFileCheck(c['watch_folder'], c['max_file_mb'])]
    checks.extend(WebsiteCheck(url, c.get('request_timeout', 5), c.get('slow_response_ms', 1000))
                  for url in c.get('sites', []))
    print('===== PYSENTINEL - WEEK 4 =====')
    results = []
    for check in checks:
        result = check.run()
        results.append(result)
        if isinstance(check, WebsiteCheck):
            log_website(result)
        status = result['status']
        print(f"{COLORS[status]}[{status}] {result['name']}: {result['detail']}\033[0m")
    save_history(results)
    print('Results saved to history.json')
    return results

def watch(every):
    tracker = AlertTracker()
    round_number = 0
    try:
        while True:
            round_number += 1
            print(f'\n--- Watch round {round_number} ---')
            results = run_monitor()
            tracker.update(results)
            path = write_status(results, every)
            print(f'Status page: {path}')
            time.sleep(every)
    except KeyboardInterrupt:
        print('\nWatch stopped cleanly. Goodbye!')

if __name__ == '__main__':
    if os.name == 'nt':
        os.system('')
    parser = argparse.ArgumentParser()
    parser.add_argument('--summary', action='store_true')
    parser.add_argument('--uptime', action='store_true')
    parser.add_argument('mode', nargs='?', choices=['watch'])
    parser.add_argument('--every', type=int, default=60)
    args = parser.parse_args()
    if args.every < 1:
        parser.error('--every must be positive')
    try:
        if args.mode == 'watch':
            watch(args.every)
        elif args.uptime:
            report()
        elif args.summary:
            show_summary()
        else:
            write_status(run_monitor())
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f'Error: {e}')
