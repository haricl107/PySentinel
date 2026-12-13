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
