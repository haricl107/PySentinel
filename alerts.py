from datetime import datetime
from config import BASE_DIR

class AlertTracker:
    def __init__(self, path=None):
        self.path = path if path is not None else BASE_DIR / 'alerts.log'
        self.counts = {}
        self.active = set()

    def update(self, results):
        messages = []
        for result in results:
            name, status = result['name'], result['status']
            self.counts[name] = self.counts.get(name, 0) + 1 if status == 'FAIL' else 0
            if self.counts[name] >= 2 and name not in self.active:
                self.active.add(name)
                messages.append(f'ALERT: {name} - {result["detail"]}')
            elif status == 'OK' and name in self.active:
                self.active.remove(name)
                messages.append(f'RECOVERED: {name}')
        for message in messages:
            line = f'{datetime.now().isoformat(timespec="seconds")} {message}'
            print(line)
            with self.path.open('a', encoding='utf-8') as f:
                f.write(line + '\n')
        return messages
