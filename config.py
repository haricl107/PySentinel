import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def load_config():
    with (BASE_DIR / 'config.json').open(encoding='utf-8') as f:
        config = json.load(f)
    for key in ('disk_path', 'watch_folder'):
        config[key] = str(BASE_DIR / Path(config[key]).expanduser())
    return config
