import os
import json
import logging
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from hash_utils import generate_hash
from config import DB_FILE, LOG_FILE, EMAIL_NOTIFICATIONS

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MonitorHandler(FileSystemEventHandler):
    def __init__(self):
        super().__init__()
        self.load_baseline()

    def load_baseline(self):
        """Loads the baseline hashes from the database file."""
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r") as f:
                self.baseline = json.load(f)
        else:
            self.baseline = {}
            logger.warning("Baseline file not found. Starting with empty data.")

    def update_baseline_file(self):
        """Saves current memory baseline to the database file."""
        with open(DB_FILE, "w") as f:
            json.dump(self.baseline, f, indent=4)

    def alert(self, message):
        """Log and print alerts."""
        print(f"[ALERT] {message}")
        logger.warning(message)
        # If EMAIL_NOTIFICATIONS is True, call email notification function here

    def on_modified(self, event):
        if not event.is_directory:
            path = os.path.normpath(event.src_path)
            self.check_file(path, "MODIFIED")

    def on_created(self, event):
        if not event.is_directory:
            path = os.path.normpath(event.src_path)
            self.check_file(path, "CREATED")

    def on_deleted(self, event):
        if not event.is_directory:
            path = os.path.normpath(event.src_path)
            if path in self.baseline:
                self.alert(f"File DELETED: {path}")
                del self.baseline[path]
                self.update_baseline_file()

    def on_moved(self, event):
        if not event.is_directory:
            src_path = os.path.normpath(event.src_path)
            dest_path = os.path.normpath(event.dest_path)
            self.alert(f"File MOVED from {src_path} to {dest_path}")
            
            # Update baseline: remove old, add new
            if src_path in self.baseline:
                file_hash = self.baseline.pop(src_path)
                self.baseline[dest_path] = file_hash
                self.update_baseline_file()

    def check_file(self, path, change_type):
        new_hash = generate_hash(path)
        if not new_hash:
            return

        if path in self.baseline:
            if self.baseline[path] != new_hash:
                self.alert(f"File MODIFIED ({change_type}): {path}")
                self.baseline[path] = new_hash
                self.update_baseline_file()
        else:
            self.alert(f"NEW File Detected: {path}")
            self.baseline[path] = new_hash
            self.update_baseline_file()
