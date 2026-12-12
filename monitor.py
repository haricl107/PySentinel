
import os
import shutil
from datetime import datetime


# 1. Convert bytes into readable units
def human_size(num_bytes):
    units = ["B", "KB", "MB", "GB", "TB"]

    size = float(num_bytes)

    for unit in units:
        if size < 1024 or unit == "TB":
            return f"{size:.2f} {unit}"
        size /= 1024


# 2. Check disk space
def disk_usage(path):
    usage = shutil.disk_usage(path)

    total = usage.total / (1024 ** 3)
    used = usage.used / (1024 ** 3)
    free = usage.free / (1024 ** 3)

    return total, used, free


# 3. Calculate folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                total_size += os.path.getsize(file_path)
            except OSError:
                continue

    return total_size


# 4. Find the largest files
def largest_files(path, n=5):
    file_list = []

    for root, dirs, files in os.walk(path):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))
            except OSError:
                continue

    file_list.sort(reverse=True)

    return file_list[:n]


# 5. Save health report to log file
def save_log(free_percent, folder_bytes):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_line = (
        f"{timestamp} | "
        f"Free Disk: {free_percent:.2f}% | "
        f"Folder Size: {human_size(folder_bytes)}\n"
    )

    with open("health_log.txt", "a", encoding="utf-8") as file:
        file.write(log_line)


# 6. Main program
def main():
    print("\n========== PySentinel System Monitor ==========")

    path = input("Enter folder path to scan (press Enter for current folder): ").strip()

    if not path:
        path = os.getcwd()

    path = os.path.abspath(os.path.expanduser(path))

    if not os.path.isdir(path):
        print("Error: Folder does not exist. Please enter a valid folder.")
        return

    try:
        total, used, free = disk_usage(path)

        free_percent = (free / total) * 100 if total else 0

        size = folder_size(path)
        big_files = largest_files(path, 5)

        print("\n---------- SYSTEM HEALTH REPORT ----------")
        print("Date and Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        print("\nDISK INFORMATION")
        print("Total Space:", human_size(total * (1024 ** 3)))
        print("Used Space:", human_size(used * (1024 ** 3)))
        print("Free Space:", human_size(free * (1024 ** 3)))
        print(f"Free Disk Percentage: {free_percent:.2f}%")

        print("\nFOLDER INFORMATION")
        print("Scanned Folder:", path)
        print("Folder Size:", human_size(size))

        print("\nTOP 5 LARGEST FILES")

        if big_files:
            for file_size, file_path in big_files:
                print(f"{human_size(file_size)} - {file_path}")
        else:
            print("No accessible files found.")

        save_log(free_percent, size)

        print("\nHealth report saved to health_log.txt")
        print("========== Monitoring Complete ==========\n")

    except OSError as error:
        print("Could not complete the health check:", error)


if __name__ == "__main__":
    main()
