import os
from monitor import disk_usage, folder_size, largest_files

class Check:
    def __init__(self, name):
        self.name = name

    def result(self, status, detail):
        return dict(name=self.name, status=status, detail=detail)

    def run(self):
        raise NotImplementedError

class DiskSpaceCheck(Check):
    def __init__(self, path, minimum):
        super().__init__('Disk Space')
        self.path, self.minimum = path, minimum

    def run(self):
        try:
            total, used, free = disk_usage(self.path)
            percent = 100 * free / total if total else 0
            status = 'FAIL' if percent < self.minimum else 'WARN' if percent < self.minimum + 5 else 'OK'
            return self.result(status, f'{percent:.2f}% free')
        except OSError as e:
            return self.result('FAIL', str(e))

class FolderSizeCheck(Check):
    def __init__(self, path, maximum):
        super().__init__('Folder Size')
        self.path, self.maximum = path, maximum

    def run(self):
        if not os.path.isdir(self.path):
            return self.result('FAIL', 'Folder not found')
        size = folder_size(self.path) / 1024**2
        status = 'FAIL' if size > self.maximum else 'WARN' if size >= self.maximum * .8 else 'OK'
        return self.result(status, f'{size:.2f} MB')

class LargeFileCheck(Check):
    def __init__(self, path, maximum):
        super().__init__('Large File')
        self.path, self.maximum = path, maximum

    def run(self):
        if not os.path.isdir(self.path):
            return self.result('FAIL', 'Folder not found')
        files = largest_files(self.path, 1)
        if not files:
            return self.result('OK', 'No accessible files')
        size, path = files[0]
        size /= 1024**2
        status = 'FAIL' if size > self.maximum else 'WARN' if size >= self.maximum * .8 else 'OK'
        return self.result(status, f'{os.path.basename(path)}: {size:.2f} MB')


import time
import requests

class WebsiteCheck(Check):
    def __init__(self, url, timeout=5, slow_ms=1000):
        super().__init__(f'Website: {url}')
        self.url, self.timeout, self.slow_ms = url, timeout, slow_ms

    def run(self):
        code, elapsed = None, None
        start = time.perf_counter()
        try:
            response = requests.get(self.url, timeout=self.timeout)
            elapsed = round((time.perf_counter() - start) * 1000, 2)
            code = response.status_code
            status = ('FAIL' if not 200 <= code < 300 else
                      'WARN' if elapsed > self.slow_ms else 'OK')
            detail = f'HTTP {code} | {elapsed:.2f} ms'
        except requests.exceptions.Timeout:
            status, detail = 'FAIL', f'Request timed out after {self.timeout}s'
        except requests.exceptions.ConnectionError:
            status, detail = 'FAIL', 'Connection failed (network or DNS unavailable)'
        except requests.exceptions.RequestException as error:
            status, detail = 'FAIL', f'Request error: {type(error).__name__}'
        result = self.result(status, detail)
        result.update(url=self.url, status_code=code, response_ms=elapsed)
        return result
