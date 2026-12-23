# PySentinel – System Health Snapshot

## Project Overview

PySentinel is a Python-based system monitoring application that checks computer storage, scans folders, identifies the largest files, and records system health information.

## Week 1 – System Health Snapshot

### Features

- Checks total, used and free disk space.
- Calculates folder sizes.
- Identifies the five largest files.
- Displays file sizes in readable formats (KB, MB, GB).
- Saves timestamped health reports.
- Handles invalid folder paths.
- Uses Python standard-library modules.

### Technologies Used

- Python
- VS Code
- os module
- shutil module
- datetime module

### Project Structure

```text
PySentinel/
├── monitor.py
├── health_log.txt
└── README.md
```

### How to Run

1. Install Python on your computer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python monitor.py
```

5. Enter a folder path or press Enter to scan the current folder.

### Output

The application displays:

- Disk information
- Folder size
- Top five largest files
- Date and time of the scan

The application also saves each run in `health_log.txt`.

## Learning Outcomes

- Python functions
- File and folder handling
- Disk usage monitoring
- Exception handling
- Working with timestamps
- File logging

## Internship

SkillMe – Python Engineering Internship

Project: PySentinel – Automated Web Intelligence & System Monitor

Week 1: System Health Snapshot

## Week 2 – Configurable Checks with Classes

Run `python main.py` three times to generate your own history, then run
`python main.py --summary` to see failure counts. No external packages needed.
The three check classes reuse the Week 1 functions. Edit `config.json` to change
thresholds or folders. Paths default to the project folder; use `~/Downloads`
to scan Downloads. Disk checks warn within five percentage points above the
minimum; size checks warn at 80% of the maximum and fail above the maximum.
Set `min_free_percent` to 101 temporarily to test failure, then restore it to 20.
History retains only the last 50 runs. Review filenames in history before sharing.


## Week 3 – Website Uptime Checks with requests

Install and run:

```bash
python -m pip install -r requirements.txt
python main.py
python main.py --uptime
python main.py --summary
```

Six URLs are configured in config.json, including a reserved .invalid hostname
for testing connection failure. Each request uses a five-second timeout
(connect/read timeout, not a strict total deadline). Successful HTTP 2xx
responses are OK, or WARN above 1000 ms; other codes and network errors are FAIL.
Redirects are followed by requests. System checks remain active.

uptime.csv appends timestamp, URL, HTTP status code, response milliseconds and
status. Uptime is the percentage of samples marked OK or WARN, not continuous
availability. Average response time includes all received HTTP responses;
network failures without responses are excluded.

To verify, run twice online, then disconnect all network connections and run
again. The monitor should report readable failures without crashing. Reconnect
and run the uptime report. The CSV starts with a header only; actual results
are generated locally. Do not publish sensitive local filenames or logs.

## Week 4 – Scheduled Monitoring, Alerts and Tests

Install dependencies with `python -m pip install -r requirements.txt`.
Run `python main.py watch --every 60` for continuous monitoring. For a short demo use `--every 5`. The interval is the sleep after each round, not a fixed wall-clock schedule. Press Ctrl+C to stop cleanly.

The watcher reloads config.json each round. Two consecutive FAIL results trigger one alert per check; WARN resets the consecutive failure count but an active alert clears only on OK. Alerts and recoveries are printed and appended to alerts.log. Counters reset when the process restarts. The reserved .invalid URL demonstrates failure. To demonstrate recovery, temporarily set min_free_percent to 101, wait two rounds, then restore 20.

Open status.html in your browser after the first round (PowerShell: `Start-Process status.html`). It is regenerated each round and refreshes automatically. Existing config keys control paths, disk and size thresholds, website URLs, request timeout and slow-response threshold. Existing --summary and --uptime commands remain available.

Run `python -m pytest -q` for four offline tests covering thresholds, alerts, uptime maths and mocked connection failure. No real network requests are made by these tests.


### Verified local execution – 23 December 2026

The following results were recorded during a Windows PowerShell run with Python 3.13:

| Verification | Result |
| --- | --- |
| Automated tests | 4 passed in 0.69s |
| Scheduled monitoring | 8 completed rounds |
| Consecutive failure alerts | 2 alerts, triggered in round 2 |
| Duplicate alert suppression | No repeated alerts in rounds 3–8 |
| HTML dashboard | status.html generated each round |
| Graceful shutdown | Watch stopped cleanly |
| Recovery logic | Automated test passed; live recovery not yet documented |

Actual terminal excerpts:

```text
python -m pytest -q
.... [100%]
4 passed in 0.69s

2026-12-23T18:30:13 ALERT: Website: https://www.wikipedia.org - HTTP 403 | 765.86 ms
2026-12-23T18:30:13 ALERT: Website: https://pysentinel-test.invalid - Connection failed (network or DNS unavailable)

Watch stopped cleanly. Goodbye!
```

HTTP 403 indicates access was forbidden, not necessarily that Wikipedia was offline. The .invalid hostname is deliberately configured to exercise failure handling.

The status page and alert log are generated locally. Actual dashboard and terminal screenshots can be added when available; the evidence above is transcribed from the recorded execution, not simulated.
