import time
import os
import signal
import sys
from watchdog.observers import Observer
from monitor import MonitorHandler
from scanner import scan_directory
from config import TARGET_FOLDER, LOG_FILE, DB_FILE

def start_monitor(path):
    """Starts the real-time monitoring of the target directory."""
    
    # Check if baseline exists, create it if not
    if not os.path.exists(DB_FILE):
        print(f"[*] Baseline not found! Scanning {path} for first-time setup...")
        scan_directory(path)

    event_handler = MonitorHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)

    print("-" * 30)
    print(" FIM TOOL: Real-time Monitor ")
    print("-" * 30)
    print(f"[*] Target Folder: {path}")
    print(f"[*] Starting monitoring... (Press Ctrl+C to stop)")
    print("-" * 30)

    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[*] Stopping monitoring...")
        observer.stop()
    
    observer.join()
    print("[*] FIM Tool stopped.")

if __name__ == "__main__":
    # Ensure logs folder exists
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    
    start_monitor(TARGET_FOLDER)
